"""Generic GGA pilot. Only this decision thread can return a game input."""

import io
import json
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from statistics import median

import numpy as np
from gga.protocol import Action
from handoff_core import (
    Reject,
    authorized,
    bind_point,
    busy,
    compile_action,
    may_steer,
    parse_commands,
    parse_plan,
    require,
)
from handoff_memory import Ledger, compact
from handoff_vision import (
    BIG_CHANGE,
    CTL_MAX_S,
    CTL_PLAN_EVERY_S,
    CTL_RESEND_S,
    CTL_STILL,
    IMG_SIDE,
    Controller,
    CtlTracker,
    ctl_compile,
    ctl_palette,
    ctl_source,
    ctl_still,
    ctl_trial,
    ctl_view,
    grid_overlay,
)
from PIL import Image

COACH = """Play the unfamiliar browser game. Learn from the supplied objective, controls and pixels.
You alone choose the goal. Your last reply is a proposal, not evidence of execution. A landed
program may be replaced before later steps. A frame is drawn before effects at that frame.
Distinguish an incorrect action, a missing dispatch and an effect still unknown. Screen movement,
timers, held samples, guesses and your own notes are not scores or proof of success. Treat a
superseded hypothesis as withdrawn. Prefer the game controls over familiar conventions.
All coordinates use the whole image grid 0..999, top left origin. Images oldest first, last NOW.
Reply using these fields, one short line per field, no preamble:
SCREEN: current visible evidence only
PLAN: one goal (for directed drags start with 'Drag right', 'Drag left', 'Drag up' or 'Drag down')
EXPECT: observable postcondition to check after execution
MODE: DIRECT or LOCATE or TRACK or RECHECK
ACT: exact action line for DIRECT; click or move only for LOCATE; none otherwise
Optional fields before CODE:
TTL_MS: integer validity from the source frame including your thinking time, at most 75000
CORRECT: earlier plan number followed by a correction if new observations refute it
TARGET: for LOCATE only, the visible object to bind; not a new strategic goal
REGION: for LOCATE only, bounding grid x0 y0 x1 y1
ALLOW: for TRACK only, space separated allowed keys or Mouse RightMouse MiddleMouse Pointer
CODE: none, keep, or one fenced python def control(s) for TRACK, always last
DIRECT if a concrete input is known: tap KEY [N]; hold KEY+KEY [MS]; hold KEY+Mouse X Y [MS];
click X Y; rclick X Y; clicks X Y N; move X Y [MS]; drag X Y X2 Y2; wait MS. Separate with semicolons.
Use scroll X Y DY alone. Up to 12 operations, total <=5000 ms, hold <=3000 ms.
Only the last hold may omit duration. Wait means no other input for that interval, not permission to act.
Use LOCATE for a stable target where only its exact position is missing. RECHECK if evidence is insufficient.
For continuous feedback use TRACK. Return CODE: keep only to renew the existing controller.
A new controller runs on each fresh frame. Return one allowed command line, '' to keep or 'DONE' to stop.
s.t seconds, s.mem dict, s.me() tracked player or None, s.find((r,g,b),tol=30) blobs with x,y,w,h,n,rgb,static,
s.moving(), s.nearest(blobs,x,y), s.lead(blob,0.2). No imports, while, I/O or external state.
Only unbounded single holds can be steered mid-program. Use current evidence and avoid repeating failed actions."""

LOCATOR = """You are a position finder, not a planner. Locate only the requested object in the latest
image within the granted rectangle. Return two integers x y on the full 0..999 image grid or MISS.
Do not select a different object, issue a command or change the objective."""

OBSERVER = """Compare two screenshots in time order. Is the specified visible condition present in the
second image? A changed timer or counter alone is not proof that an object moved. Do not infer what
was pressed or why. Return only YES, NO or UNKNOWN."""


@dataclass(frozen=True)
class Snapshot:
    frame: int
    scene: int
    image: object
    small: object


@dataclass
class Request:
    role: str
    source: Snapshot
    future: object
    number: int
    cursor: int
    conversation: object = None


@dataclass
class Program:
    plan: object
    issued: int
    tool: str
    command: str
    before: object
    open_hold: bool
    landed: int | None = None


def changed(a, b):
    return float(np.abs(a - b).mean())


def patch(image, point):
    x = round(point[0] * (image.width - 1) / 999)
    y = round(point[1] * (image.height - 1) / 999)
    return np.asarray(image.crop((x - 16, y - 16, x + 16, y + 16)), dtype=np.float32) / 255


def validate_target(ops, ref, current):
    require(ref.scene == current.scene and ref.image.size == current.image.size, "scene invalidated")
    # A local disappearance can be too small to register as a global scene cut.
    for op in ops:
        for j in range(0, len(op.xy), 2):
            p = op.xy[j : j + 2]
            require(
                changed(patch(ref.image, p), patch(current.image, p)) < 0.10, "target patch changed"
            )


class HandoffPilot:
    def __init__(self, manager, conversation, context=262144, pool=None):
        self.manager = manager
        self.new_conversation = conversation
        self.threshold = context - 32768
        self.pool = pool or ThreadPoolExecutor(max_workers=1)
        self.request = None
        self.epoch = 0
        self.reset_game()

    def reset_game(self):
        self.epoch += 1
        self.scene = 0
        self.number = 0
        self.last_frame = -1
        self.last_elapsed = -1
        self.last_coach = -1
        self.delays = deque(maxlen=12)
        self.locator_delays = deque(maxlen=6)
        self.history = deque(maxlen=48)
        self.ledger = Ledger()
        self.convo = self.new_conversation()
        self.pending = self.running = self.queued = None
        self.tracker = CtlTracker()
        self.samples = deque(maxlen=3)
        self.controller = self.grant = None
        self.releasing = False
        self.release_at = None
        self.previous_keys = None
        self.last_tick = None
        self.mode = "idle"
        self.last_action = "none"
        # A running HTTP request is not cancellable. Its copy of the old conversation
        # cannot update this episode. Drain it before admitting another model request.
        if self.request:
            self.request.future.cancel()
            self.request.role = "expired"

    def _event(self, name, plan=None, **attrs):
        self.ledger.add(name, self.last_frame, plan, **attrs)

    def _earliest(self, frame, locate=False):
        # An estimate for admission, not a promise. Check the real receipt separately.
        delay = max(self.grid, median(self.delays) if self.delays else self.grid)
        if locate:
            delay += median(self.locator_delays) if self.locator_delays else self.grid
        return frame + delay

    def _revoke(self, why):
        if self.request and self.request.role != "expired":
            self.request.future.cancel()
            self.request.role = "expired"
        if self.grant:
            self._event("track_stopped", self.grant, reason=why)
        self.controller = self.grant = None
        if self.queued:
            self._event("withdrawn", self.queued[0], reason=why)
        self.queued = None
        self.releasing = True

    def _observe(self, obs):
        with Image.open(io.BytesIO(obs.image)) as raw:
            image = raw.convert("RGB")
        image.thumbnail((IMG_SIDE, IMG_SIDE))
        small = np.asarray(image.resize((96, 54)), dtype=np.float32) / 255
        old = self.last_tick
        switch = old and (old.image.size != image.size or changed(old.small, small) > BIG_CHANGE)
        if switch:
            self.scene += 1
            self._event("scene_changed", scene=self.scene)
            self._revoke("scene change")
            self.history.clear()
            self.samples.clear()
            self.tracker = CtlTracker()
        now = Snapshot(obs.frame, self.scene, image, small)
        self.last_tick = now
        self.history.append(now)
        view = ctl_view(image, None)
        self.tracker.update(view, obs.elapsed_s, self.previous_keys, scene_change=bool(switch))
        self.samples.append((obs.elapsed_s, view))
        self.previous_keys = "hold " + "+".join(obs.held["keys"]) if obs.held.get("keys") else None
        self.ledger.held(obs)
        return now

    def _receive(self, obs, now):
        receipt = obs.last_action or {}
        pending, self.pending = self.pending, None
        dropped = bool(receipt.get("dropped"))
        if self.release_at is not None:
            at = receipt.get("frame")
            confirmed = (
                receipt.get("ok") is True
                and receipt.get("tool") == "wait"
                and not dropped
                and not receipt.get("error")
                and not receipt.get("notice")
                and type(at) is int
                and self.release_at < at <= obs.frame
            )
            self._event(
                "release_landed" if confirmed else "release_unconfirmed",
                self.running.plan if self.running else None,
                issued=self.release_at,
                at=at,
                replaced=receipt.get("replaced"),
            )
            self.release_at = None
            if confirmed or not busy(obs):
                self.running = None
        if pending is not None:
            frame = receipt.get("frame")
            valid = (
                receipt.get("ok") is True
                and not dropped
                and not receipt.get("error")
                and not receipt.get("notice")
                and receipt.get("tool") == pending.tool
                and type(frame) is int
                and pending.issued < frame <= obs.frame
            )
            if not valid:
                self._event(
                    "unconfirmed",
                    pending.plan,
                    command=pending.command,
                    reason=str(receipt.get("error") or receipt.get("notice") or "invalid receipt")[
                        :130
                    ],
                )
                self._revoke("receipt mismatch")
            else:
                prior = self.running
                if receipt.get("replaced"):
                    self._event(
                        "interrupted",
                        prior.plan if prior else None,
                        by=pending.plan.number,
                        released=receipt["replaced"].get("released", {}),
                    )
                pending.landed = frame
                self.delays.append(frame - pending.issued)
                self.running = pending
                self._event(
                    "landed",
                    pending.plan,
                    at=frame,
                    issued=pending.issued,
                    tool=pending.tool,
                    command=pending.command,
                    late=frame >= pending.plan.expires,
                    keys=obs.held.get("keys", []),
                    buttons=obs.held.get("buttons", []),
                    remaining_steps=sum(s["start_frame"] > obs.frame for s in obs.program),
                )
                if frame >= pending.plan.expires:
                    self._revoke("late landing")
        if dropped:
            self._event("dropped", reason=str(receipt["dropped"])[:160])
            self._revoke("input dropped")
        if self.running and obs.frame > self.running.landed and not busy(obs):
            p = self.running
            # This is a visual observation, not a claim about the cause or the score.
            self._event(
                "post_frame",
                p.plan,
                at=obs.frame,
                landed=p.landed,
                scene_changed=p.plan.scene != now.scene,
                pixel_delta=round(changed(p.before.small, now.small), 4),
                effect="unverified",
            )
            self.running = None
            if (
                not self.request
                and not self.releasing
                and p.plan.mode in ("DIRECT", "LOCATE")
                and p.tool != "wait"
                and not dropped
            ):
                # No prior opinions, actions or Coach conversation go to this independent check.
                images = [grid_overlay(p.before.image), grid_overlay(now.image)]
                future = self.pool.submit(
                    self.manager.flash.generate, OBSERVER, images, p.plan.expected, "", 12, "line"
                )
                self.request = Request("observer", now, future, p.plan.number, len(self.ledger.events))

    def _schedule_coach(self, obs, now):
        if not self.manager.ready():
            self.mode = "not_ready"
            return
        self.number += 1
        copy = self.new_conversation()
        # Copy message dictionaries before any pressure edit or backend format migration.
        copy.messages = [m.copy() for m in self.convo.messages]
        copy.turns, copy.tokens, copy.trims = self.convo.turns, self.convo.tokens, self.convo.trims
        compact(copy, self.threshold, self.ledger, obs.frame)
        older = next((v for v in reversed(self.history) if v.frame <= obs.frame - 3 * self.fps), None)
        frames = [now] if older is None or changed(older.small, now.small) < 0.004 else [older, now]
        text = {
            "objective": obs.info.get("description", ""),
            "controls": obs.info.get("controls", ""),
            "plan_id": self.number,
            "scene": self.scene,
            "fps": self.fps,
            "frames": [v.frame for v in frames],
            "remaining_s": obs.info.get("remaining_s"),
            "held": obs.held,
            "remaining_program_s": obs.program_left_s,
        }
        status = (
            self.controller.status(obs.elapsed_s) + "\n" + self.controller.src
            if self.controller
            else "none"
        )
        prompt = (
            json.dumps(text, ensure_ascii=False)
            + "\nDelivery ledger: "
            + self.ledger.summary()
            + "\nController: "
            + status
            + "\nPixel hints:\n"
            + ctl_palette(self.tracker.view, self.tracker.prev, tracker=self.tracker)
        )
        future = self.pool.submit(
            self.manager.flash.generate,
            COACH,
            [grid_overlay(v.image) for v in frames],
            prompt,
            "",
            self.manager.timing["PLAN_MAX_TOKENS"],
            "plan",
            None,
            copy,
        )
        self.request = Request("coach", now, future, self.number, len(self.ledger.events), copy)
        self.last_coach = obs.frame
        self.mode = "thinking"

    def _schedule_locator(self, plan, now):
        prompt = json.dumps(
            {
                "target": plan.target,
                "region": plan.region,
                "frame": now.frame,
                "operation": plan.act,
                "scene": plan.scene,
            },
            ensure_ascii=False,
        )
        future = self.pool.submit(
            self.manager.flash.generate, LOCATOR, [grid_overlay(now.image)], prompt, "", 16, "line"
        )
        self.request = Request("locator", now, future, plan.number, len(self.ledger.events))
        self.mode = "locating"

    def _poll(self, now):
        job = self.request
        if not job or not job.future.done():
            return
        self.request = None
        if job.role == "expired" or job.source.scene != now.scene:
            self._event("stale_reply", request_id=job.number)
            return
        if job.future.cancelled() or job.future.exception() is not None:
            failure = None if job.future.cancelled() else job.future.exception()
            if job.role == "coach" and job.conversation.tokens >= 10**9:
                self.convo.tokens = job.conversation.tokens
            if isinstance(failure, (OSError, ConnectionError)):
                self.manager.state = "starting"
            self.queued = None
            reason = type(failure).__name__ if failure else "cancelled"
            self._event("worker_failure", request_id=job.number, role=job.role, reason=reason)
            return
        try:
            reply = job.future.result()
            require(isinstance(reply, str), "expected a text reply")
            if job.role == "observer":
                verdict = reply.strip().upper().rstrip(".")
                if verdict not in ("YES", "NO"):
                    verdict = "UNKNOWN"
                self._event(
                    "visual_check",
                    self.ledger.proposals[job.number],
                    observed=job.source.frame,
                    condition_visible=verdict,
                    causality="unknown",
                )
                return
            if job.role == "locator":
                self.locator_delays.append(now.frame - job.source.frame)
                require(
                    self.queued and self.queued[0].number == job.number, "locator no longer owns task"
                )
                plan = self.queued[0]
                command = bind_point(plan, reply)
                self.queued = (plan, job.source, command)
                return
            plan = parse_plan(reply, job.number, now.scene, job.source.frame, self.fps, int(CTL_MAX_S))
            require(self._earliest(now.frame, plan.mode == "LOCATE") < plan.expires, "late proposal")
            self.convo = job.conversation
            self.ledger.cursor = job.cursor
            self.ledger.propose(plan, now.frame)
            self.queued = (plan, job.source, None)
        except Reject as e:
            self.queued = None
            self._event("recheck", request_id=job.number, reason=str(e)[:150])

    def _install(self, plan, obs):
        if plan.code.lower() == "keep":
            require(self.controller is not None, "no controller to renew")
            require(plan.allowed <= self.grant.allowed, "keep cannot widen permissions")
        else:
            require(
                plan.code.startswith("```python")
                and plan.code.endswith("```")
                and plan.code.count("```") == 2,
                "incomplete controller block",
            )
            code = ctl_source(plan.code)
            require(
                code and code.strip() == plan.code[9:-3].strip(),
                "controller was truncated or rewritten",
            )
            if not self.controller or code != self.controller.src:
                fn, err = ctl_compile(code)
                require(fn is not None, err)
                failure = ctl_trial(fn, code, list(self.samples), self.tracker)
                require(not failure, failure)
                self.controller = Controller(fn, code, obs.elapsed_s)
        self.grant = plan
        self.last_coach = obs.frame
        self.controller.renewed = obs.elapsed_s
        self._event("track_granted", plan, allowed=sorted(plan.allowed))

    def _send(self, plan, command, obs, now, ops):
        require(self.pending is None, "unacknowledged action")
        require(plan.scene == now.scene and self._earliest(now.frame) < plan.expires, "stale action")
        action = compile_action(ops, self.width, self.height)
        self.pending = Program(
            plan, now.frame, action.tool, command, now, len(ops) == 1 and ops[0].refreshable
        )
        self._event(
            "submitted",
            plan,
            command=command,
            tool=action.tool,
            source=plan.source,
            owner=plan.mode,
            deadline=plan.expires,
        )
        self.last_action = command
        self.mode = plan.mode.lower()
        return action

    def _accept(self, obs, now):
        plan, source, bound = self.queued
        require(plan.scene == now.scene and self._earliest(now.frame) < plan.expires, "expired task")
        if plan.mode == "TRACK":
            renewing = self.grant and plan.code.lower() == "keep" and plan.allowed == self.grant.allowed
            if busy(obs) and not renewing:
                return self._release()
            self._install(plan, obs)
            self.queued = None
            return None
        if self.controller:
            self._event("track_stopped", self.grant, reason="handoff")
            self.controller = self.grant = None
        if busy(obs):
            # Cancel a refreshable hold before a new owner, then revalidate on a fresh frame.
            return self._release()
        if plan.mode == "RECHECK":
            self.queued = None
            self._event("observe_again", plan)
            return Action("skip")
        if plan.mode == "LOCATE" and bound is None:
            if not self.request:
                self._schedule_locator(plan, now)
            return Action("skip")
        command = bound or plan.act
        ops = parse_commands(command)
        validate_target(ops, source, now)
        self.queued = None
        return self._send(plan, command, obs, now, ops)

    def _track(self, obs, now):
        plan, c = self.grant, self.controller
        require(self._earliest(now.frame) < plan.expires, "controller deadline")
        c.still = c.still + 1 if ctl_still(self.tracker.view, self.tracker.prev) else 0
        require(c.still < CTL_STILL, "frozen scene")
        line, err = c.call(self.tracker.view, self.tracker.prev, obs.elapsed_s, self.tracker)
        require(not err, err)
        require(line.upper() != "DONE", "controller returned control")
        if not line:
            require(obs.elapsed_s - max(c.last_t, c.t0) < 5, "quiet controller")
            return Action("skip")
        ops = parse_commands(line)
        authorized(ops, plan.allowed)
        if (
            len(ops) == 1
            and ops[0].refreshable
            and c.last == line
            and busy(obs)
            and obs.elapsed_s - c.last_t < CTL_RESEND_S
        ):
            return Action("skip")
        c.last, c.last_t = line, obs.elapsed_s
        return self._send(plan, line, obs, now, ops)

    def _release(self):
        self.mode = "release"
        self._event("release_requested", self.running.plan if self.running else None)
        self.release_at = self.last_frame
        self.releasing = True
        return Action("wait", {"duration_ms": 50, "release_inputs": True})

    def step(self, obs, tools):
        if obs.elapsed_s < self.last_elapsed or (
            obs.elapsed_s == self.last_elapsed and not obs.last_action
        ):
            self.reset_game()
        elif any(
            x.get("code") in ("reload", "relaunch") for x in (obs.last_action or {}).get("dropped", [])
        ):
            # A browser reset invalidates positions and grants, not facts about the same game.
            self.scene += 1
            self._revoke("browser reset")
            self.history.clear()
            self.samples.clear()
            self.tracker = CtlTracker()
            self.last_tick = self.previous_keys = None
        if obs.frame is None or obs.frame <= self.last_frame:
            return Action("skip")
        self.last_frame, self.last_elapsed = obs.frame, obs.elapsed_s
        self.fps, self.grid = int(obs.info.get("fps", 20)), int(obs.info.get("grid_frames", 4))
        self.mode = "observe"
        try:
            now = self._observe(obs)
            self.width = int(obs.info.get("width", now.image.width))
            self.height = int(obs.info.get("height", now.image.height))
            self._receive(obs, now)
            if self.releasing:
                if busy(obs):
                    if self.running and self.running.tool == "wait":
                        self.mode = "committed"
                        return Action("skip")
                    return self._release()
                self.releasing = False
            self._poll(now)
            # Only refresh open steering. A click, drag, timed combo or exclusive wait
            # must finish, and a direct action requires a strictly later observation.
            if self.running:
                refresh = self.running.open_hold and self.controller and may_steer(obs)
                if not refresh:
                    self.mode = "committed"
                    return Action("skip")
            if self.queued:
                act = self._accept(obs, now)
                if act is not None:
                    return act
            if self.controller:
                action = self._track(obs, now)
                if (
                    not self.request
                    and self.controller.n > 1
                    and now.frame - self.last_coach >= self.fps * CTL_PLAN_EVERY_S
                ):
                    # The ledger says submitted, not landed, even when the review starts in this tick.
                    try:
                        self._schedule_coach(obs, now)
                    except (RuntimeError, OSError, ValueError, TypeError) as exc:
                        self._event("review_unavailable", reason=str(exc)[:120])
                return action
            if not self.request and not busy(obs):
                self._schedule_coach(obs, now)
            return Action("skip")
        except (Reject, ValueError, RuntimeError) as exc:
            self._event("recheck", reason=str(exc)[:150])
            self._revoke("invalid input or lost control")
            return self._release() if busy(obs) else Action("skip")
