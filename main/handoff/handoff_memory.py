"""Per-episode facts and a bounded, append-first view for the planner."""

import json
import re
from collections import Counter


class Ledger:
    def __init__(self):
        self.events = []
        self.cursor = 0
        self.proposals = {}
        self.revisions = {}
        self.seen_keys = Counter()
        self.last_held = set()

    def add(self, kind, frame, plan=None, **details):
        row = dict(event=kind, frame=frame, plan=plan.number if plan else None, **details)
        self.events.append(row)
        return row

    def propose(self, plan, frame):
        self.proposals[plan.number] = plan
        self.add(
            "proposed",
            frame,
            plan,
            source=plan.source,
            mode=plan.mode,
            act=plan.act,
            goal=plan.goal,
            expect=plan.expected,
            expires=plan.expires,
        )
        # A later model claim may retract a hypothesis, never an observed receipt.
        match = re.fullmatch(r"([0-9]{1,6})\s+(.+)", plan.correction)
        if match:
            prior = int(match[1])
            if prior < plan.number and prior in self.proposals:
                self.revisions[prior] = match[2][:200]
                self.add(
                    "revised_hypothesis", frame, plan, supersedes=prior, note=self.revisions[prior]
                )

    def held(self, obs):
        # A point sample does not prove the absence of an intervening tap.
        now = set(obs.held.get("keys", ())) | {"mouse:" + b for b in obs.held.get("buttons", ())}
        if now != self.last_held:
            self.add("held_sample", obs.frame, keys=sorted(now))
            self.seen_keys.update(now - self.last_held)
            self.last_held = now

    def summary(self, cursor=None):
        rows = self.events[self.cursor if cursor is None else cursor :]
        notable = [r for r in rows if r["event"] not in ("submitted", "held_sample", "landed")]
        landed = [r for r in rows if r["event"] == "landed"]
        # Include the last plan's actual delivery even if a long controller trace intervened.
        recent = [r for r in rows if r["event"] != "held_sample"][-5:]
        commands = Counter(r["command"][:100] for r in landed)
        return json.dumps(
            {
                "events": dict(Counter(r["event"] for r in rows)),
                "recent": recent,
                "important": notable[-3:],
                "landed_top": commands.most_common(5),
                "most_recent_held": sorted(self.last_held),
                "sampled_rises": dict(self.seen_keys.most_common(12)),
                "superseded_hypotheses": list(self.revisions.items())[-4:],
            },
            ensure_ascii=False,
            separators=(",", ":"),
        )


def compact(convo, threshold, ledger, frame):
    """Only change a prefix under pressure. Keep one anchor per older turn on the first pass."""
    if convo.tokens < threshold or len(convo.messages) <= 4:
        return
    # No full tokenization in the observation thread. Use the next measured total to decide
    # on stronger compaction. A failed oversized request marks tokens with V1's sentinel.
    stage = min(2, convo.trims) if convo.tokens < threshold + 16384 else 2
    while stage < 2:
        removed = 0
        for old in convo.messages[:-4]:
            if old["role"] != "user" or not isinstance(old["content"], list):
                continue
            images = [p for p in old["content"] if p["type"] == "image_url"]
            keep = images[-1:] if stage == 0 else []
            if len(keep) == len(images):
                continue
            removed += len(images) - len(keep)
            texts = [p for p in old["content"] if p["type"] == "text"]
            old["content"] = (
                keep
                + [
                    {
                        "type": "text",
                        "text": "[Archive: only NOW retained.]"
                        if keep
                        else "[Archive: images omitted.]",
                    }
                ]
                + texts
            )
        if removed:
            break
        # With only one image per request there were no duplicate views to remove.
        # Drop archive images before sacrificing the text dialogue.
        stage += 1
    if stage == 2:
        # Keep the most recent pairs, not V1's three-pair reset on every crossing.
        pairs = max(2, min(16, len(convo.messages) // 4))
        convo.messages = convo.messages[-2 * pairs :]
    convo.trims = stage + 1
    ledger.add(
        "context_pressure",
        frame,
        stage=stage,
        prior_tokens=convo.tokens,
        kept_pairs=len(convo.messages) // 2,
    )
    convo.tokens = 0
