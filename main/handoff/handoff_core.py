"""Typed action requests for the GGA handoff agent. No game IDs or score readers."""

import re
from dataclasses import dataclass

from gga.protocol import MAX_KEYS, MAX_STEPS, Action, valid_key

GRID = 999
MAX_PROGRAM_MS = 5000
OPEN_MS = 1600
MOUSE = {"Mouse": "left", "RightMouse": "right", "MiddleMouse": "middle"}


class Reject(ValueError):
    """The request cannot be dispatched as written."""


def require(ok, reason):
    if not ok:
        raise Reject(reason)


def number(text, minimum, maximum):
    require(re.fullmatch(r"-?[0-9]{1,6}", text), "expected an integer")
    value = int(text)
    require(minimum <= value <= maximum, "value outside allowed range")
    return value


def key_name(name):
    if len(name) == 1 and name.isalpha():
        name = name.lower()
    require(valid_key(name), "unknown key")
    return name


def capability(name):
    return name if name in MOUSE or name == "Pointer" else key_name(name)


@dataclass(frozen=True)
class Command:
    verb: str
    xy: tuple = ()
    keys: tuple = ()
    buttons: tuple = ()
    ms: int = 0
    count: int = 1
    delta: int = 0

    @property
    def refreshable(self):
        return self.verb == "hold" and not self.ms


def parse_one(line):
    words = line.split()
    require(words, "empty operation")
    verb, args = words[0], words[1:]
    if verb in ("click", "rclick", "move", "drag", "scroll", "clicks"):
        expected = {"drag": 4, "scroll": 3, "clicks": 3}.get(verb, 2)
        require(len(args) == expected or (verb == "move" and len(args) == 3), "wrong pointer arguments")
        coords = tuple(number(x, 0, GRID) for x in args[: 4 if verb == "drag" else 2])
        if verb == "move" and len(args) == 3:
            return Command(verb, coords, ms=number(args[2], 1, 3000))
        if verb == "scroll":
            dy = number(args[2], -2000, 2000)
            require(dy, "zero scroll")
            return Command(verb, coords, delta=dy)
        if verb == "drag":
            require(coords[:2] != coords[2:], "zero length drag")
        count = number(args[2], 1, 40) if verb == "clicks" else 1
        buttons = () if verb == "move" else ("right" if verb == "rclick" else "left",)
        return Command(verb, coords, buttons=buttons, count=count)
    if verb == "wait":
        require(len(args) == 1, "wait needs milliseconds")
        return Command(verb, ms=number(args[0], 1, MAX_PROGRAM_MS))
    if verb == "tap":
        require(1 <= len(args) <= 2, "tap needs a single key and optional count")
        count = number(args[1], 1, 20) if len(args) == 2 else 1
        return Command(verb, keys=(key_name(args[0]),), count=count)
    require(verb == "hold" and len(args) in (1, 2, 3, 4), "invalid operation")
    parts = args[0].split("+")
    keys = tuple(key_name(k) for k in parts if k not in MOUSE)
    buttons = tuple(MOUSE[k] for k in parts if k in MOUSE)
    require(len(keys) <= MAX_KEYS and len(set(keys)) == len(keys), "invalid key chord")
    require(len(set(buttons)) == len(buttons), "duplicate button")
    xy = tuple(number(x, 0, GRID) for x in args[1:3]) if len(args) >= 3 else ()
    require(bool(buttons) == bool(xy), "mouse hold requires a point")
    ms = number(args[-1], 1, 3000) if len(args) in (2, 4) else 0
    return Command(verb, xy, keys, buttons, ms)


def parse_commands(text):
    # Refuse the whole proposal, never reinterpret a sentence or silently drop a suffix.
    require(
        isinstance(text, str) and len(text) <= 512 and len(text.splitlines()) == 1,
        "one command line required",
    )
    ops = tuple(parse_one(s) for s in text.split(";"))
    require(1 <= len(ops) <= 12, "too many operations")
    require(len(ops) == 1 or not any(o.verb == "scroll" for o in ops), "scroll must stand alone")
    require(not any(o.refreshable for o in ops[:-1]), "only the final hold may be open")
    return ops


def authorized(ops, allowed):
    for op in ops:
        require(set(op.keys) <= allowed, "controller key not granted")
        require(
            set(op.buttons) <= {MOUSE[k] for k in allowed if k in MOUSE},
            "controller button not granted",
        )
        if op.verb in ("move", "drag", "scroll"):
            require("Pointer" in allowed, "pointer operation not granted")
        require(op.verb != "scroll", "scroll requires a direct task")


def compile_action(ops, width, height):
    def point(xy):
        return {"x": round(xy[0] * (width - 1) / GRID), "y": round(xy[1] * (height - 1) / GRID)}

    op = ops[0]
    if len(ops) == 1:
        if op.verb == "wait":
            return Action("wait", {"duration_ms": op.ms, "release_inputs": True})
        if op.verb == "tap" and op.count == 1:
            return Action("press_key", {"key": op.keys[0]})
        if op.verb in ("click", "rclick"):
            return Action("click", dict(point(op.xy), button=op.buttons[0]))
        if op.verb == "move" and not op.ms:
            return Action("move", point(op.xy))
        if op.verb == "drag":
            dest = point(op.xy[2:])
            return Action("drag", dict(point(op.xy), x2=dest["x"], y2=dest["y"]))
        if op.verb == "scroll":
            return Action("scroll", dict(point(op.xy), dy=op.delta))
    steps = []

    def add(ms, keys=(), buttons=(), xy=()):
        step = {"keys": list(keys), "buttons": list(buttons), "duration_ms": ms}
        if xy:
            step.update(point(xy))
        steps.append(step)

    for op in ops:
        if op.verb == "tap":
            for _ in range(op.count):
                add(70, op.keys)
                add(40)
        elif op.verb in ("click", "rclick", "clicks"):
            add(20, xy=op.xy)
            for _ in range(op.count):
                add(50, buttons=op.buttons)
                add(40)
        elif op.verb == "drag":
            # A sequence cannot embed a native drag. Preserve press, held moves and release
            # as separate frames, and reject an oversized chain instead of truncating it.
            x0, y0, x1, y1 = op.xy
            add(50, xy=op.xy)
            add(100, buttons=op.buttons)
            for j in range(1, 7):
                xy = (x0 + round((x1 - x0) * j / 6), y0 + round((y1 - y0) * j / 6))
                add(50, buttons=op.buttons, xy=xy)
            add(50)
        elif op.verb == "move":
            add(op.ms or 50, xy=op.xy)
        elif op.verb == "wait":
            add(op.ms)
        elif op.verb == "hold":
            add(op.ms or OPEN_MS, op.keys, op.buttons, op.xy)
        else:
            raise Reject("unsupported sequence")
    add(0)
    require(
        len(steps) <= MAX_STEPS and sum(s["duration_ms"] for s in steps) <= MAX_PROGRAM_MS,
        "program exceeds safe dispatch budget",
    )
    return Action("sequence", {"steps": steps})


@dataclass(frozen=True)
class Plan:
    number: int
    scene: int
    source: int
    expires: int
    mode: str
    goal: str
    expected: str
    act: str
    target: str = ""
    region: tuple = ()
    allowed: frozenset = frozenset()
    code: str = ""
    correction: str = ""


def parse_plan(reply, number_id, scene, frame, fps, max_age):
    parts = re.split(r"(?im)^\s*CODE\s*:\s*", reply, maxsplit=1)
    fields = {}
    for line in parts[0].splitlines():
        if not line.strip():
            continue
        name, sep, value = line.partition(":")
        name = name.strip().upper()
        require(
            sep
            and name
            in {
                "SCREEN",
                "PLAN",
                "EXPECT",
                "MODE",
                "ACT",
                "TARGET",
                "REGION",
                "ALLOW",
                "TTL_MS",
                "CORRECT",
            },
            "unexpected plan field",
        )
        require(name not in fields and len(value) <= 700, "duplicate or long plan field")
        fields[name] = value.strip()
    require(all(fields.get(k) for k in ("SCREEN", "PLAN", "EXPECT", "MODE", "ACT")), "incomplete plan")
    mode = fields["MODE"].upper()
    require(mode in ("DIRECT", "LOCATE", "TRACK", "RECHECK"), "bad mode")
    ttl = number(fields.get("TTL_MS", str(max_age * 1000)), 1, max_age * 1000)
    expires = frame + (ttl * fps + 999) // 1000
    act, goal = fields["ACT"], fields["PLAN"]
    code = parts[1].strip() if len(parts) == 2 else "none"
    region, allowed = (), frozenset()
    if mode != "TRACK":
        require(code.lower() == "none", "only TRACK can install a controller")
    if mode == "DIRECT":
        ops = parse_commands(act)
        if ops[0].verb == "drag":
            direction = re.match(r"drag\s+(left|right|up|down)\b", goal, re.IGNORECASE)
            if direction:
                x, y, u, v = ops[0].xy
                require(
                    {"right": u - x, "left": x - u, "up": y - v, "down": v - y}[direction[1].lower()]
                    > 0,
                    "drag direction contradicts plan",
                )
    elif mode == "LOCATE":
        require(act in ("click", "move") and fields.get("TARGET"), "need locator target and verb")
        region = tuple(number(x, 0, GRID) for x in fields.get("REGION", "").split())
        require(
            len(region) == 4 and region[0] < region[2] and region[1] < region[3], "invalid locator box"
        )
    elif mode == "TRACK":
        require(act.lower() == "none" and code.lower() != "none", "controller and direct act conflict")
        allowed = frozenset(capability(k) for k in fields.get("ALLOW", "").split())
        require(allowed and len(allowed) <= 24, "missing or excessive controller permissions")
    else:
        require(act.lower() == "none", "recheck cannot act")
    return Plan(
        number_id,
        scene,
        frame,
        expires,
        mode,
        goal,
        fields["EXPECT"],
        act,
        fields.get("TARGET", ""),
        region,
        allowed,
        code,
        fields.get("CORRECT", ""),
    )


def bind_point(plan, reply):
    require(plan.mode == "LOCATE", "not a locator task")
    match = re.fullmatch(r"([0-9]{1,3})[ \t]+([0-9]{1,3})", reply.strip())
    require(match, "locator returned no valid point")
    x, y = map(int, match.groups())
    x0, y0, x1, y1 = plan.region
    require(x0 <= x <= x1 and y0 <= y <= y1, "point outside granted region")
    return f"{plan.act} {x} {y}"


def busy(obs):
    # A terminal neutral watchdog step remains visible long after a program finishes.
    return bool(
        obs.program_left_s > 0
        or obs.held.get("keys")
        or obs.held.get("buttons")
        or any(
            step["end_frame"] > obs.frame and (step["keys"] or step["buttons"]) for step in obs.program
        )
    )


def may_steer(obs):
    # Only an already-running open hold can be replaced by the same tracking owner.
    return not any(s["start_frame"] > obs.frame and (s["keys"] or s["buttons"]) for s in obs.program)
