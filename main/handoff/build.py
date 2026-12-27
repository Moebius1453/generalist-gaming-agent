"""Build the standalone candidate from the tracked V1 notebook. No uploads or installs."""

import argparse
import ast
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "gga_v1_baseline.ipynb"
SOURCE_SHA = "bbc552dcf61978e1675ff116b4ddffe3e5b1ff5a9a7ed5be09245ac9dc29d3ec"
ORIGINAL = "dfranzen/intel-qwen3.8-flash-next-w4a16-autoround"
TARGET = "dfranzen/albucino-qwen3.8-flash-next-w4a16-fp8ple"
DRAFT = "dfranzen/albucino-qwen3-8-flash-next-drafter"


def source_cells():
    raw = json.loads(BASE.read_bytes())["cells"]
    cells = [["".join(c["source"]), c["cell_type"]] for c in raw]
    canonical = json.dumps(cells, ensure_ascii=False, separators=(",", ":")).encode()
    if hashlib.sha256(canonical).hexdigest() != SOURCE_SHA:
        raise ValueError("The tracked V1 source changed; review extraction boundaries first")
    return [c[0] for c in cells]


def once(text, old, new):
    if text.count(old) != 1:
        raise ValueError("Unexpected V1 source: " + old[:64])
    return text.replace(old, new)


def vision_module(source):
    # Only the pixel tracker, existing restricted controller API and grid renderer are reused.
    body = (
        source[: source.index("\n")]
        + "\n"
        + source[source.index("import contextlib, dataclasses") : source.index("CTL_PLAN_EVERY_S =")]
        + source[source.index("CTL_PLAN_EVERY_S =") : source.index("PROBE_OPEN_S =")]
        + source[source.index("IMG_SIDE =") : source.index("FROZEN_EPS =")]
        + source[source.index("BIG_CHANGE =") : source.index("UNSTICK_AFTER =")]
        + source[source.index("def _clamp(") : source.index("# ---- command language:")]
        + source[source.index("def _font(") : source.index("# ---- pixels ---")]
    )
    body = once(body, "line = out.splitlines()[0].strip() if out else ''", "line = out")
    return (
        body
        + """
from handoff_core import Reject, parse_commands


def parse_program(line):
    try:
        return parse_commands(line)
    except Reject:
        return ()
"""
    )


def launcher(source):
    text = once(
        source,
        "CTX=64 * 1024,           # the stateful coach's conversation runs to ~45k tokens (CONVO_BIG)",
        "CTX=256 * 1024,",
    )
    text = once(text, "CHUNK=8192", "CHUNK=4096")
    text = once(text, 'KVDTYPE="fp8_e4m3"', 'KVDTYPE="bf16"')
    text = (
        text[: text.index("    prebuilt =")] + text[text.index("    if not Path(SGLANG).exists() or") :]
    )
    if not text.index("    precache(str(WHEELHOUSE_DIR))") < text.index(
        "    FLASH_ARGS, FLASH_ENV = _prepare_flashnext("
    ):
        raise ValueError("Wheelhouse must be cached before installing or launching")
    if text.count('CFG["KVDTYPE"]') != 2:
        raise ValueError("Expected one shared target and draft KV configuration")
    return text


def backend(source):
    text = source[: source.index("CONVO_TRIM_AT =")] + source[source.index("COACH_STATS.update(") :]
    # Never attach the failed attempt's reasoning to a different, retried answer.
    text = once(
        text,
        "            ch2, usage2 = self._post_full(fb, 60)",
        """            ch2, usage2 = self._post_full(fb, 60)
            thought = ''
            if ch2.get('finish_reason') == 'length':
                raise ValueError('Incomplete Coach retry')""",
    )
    return text


ENTRY = """from solvers.dispatch import Agent as Dispatch
from handoff_pilot import HandoffPilot


class Agent(Dispatch):
    def __init__(self):
        super().__init__(fallback=HandoffPilot(MANAGER, CoachConvo, CFG['CTX']))
"""

CREDIT = """# GGA Handoff 256K

Private candidate for a single RTX PRO 6000. The planner owns the objective. Generic inputs pass
through one decision loop; the locator and controller may only act inside their grants.

Built from the tracked V1 baseline. Runtime and visual controller utilities adapted from
[QwenFN](https://www.kaggle.com/code/nihilisticneuralnet/gga-qwenfn-agent?scriptVersionId=373376666),
the [background Coach](https://www.kaggle.com/code/lightningv08/0-294-qwen3-8-flash-next-125b-background-coach)
lineage and dfranzen's Pennyroyal serving stack. The four original sample solvers and dispatch are
retained from V1, credited to [Tong Hui Kang](https://www.kaggle.com/code/huikang/gga-public-solver).
Weights: Qwen3.8-Flash-Next, Intel AutoRound, RadixArk FP8 PLE, Albucino and dfranzen.
"""


def build():
    src = source_cells()
    setup = src[6].replace(ORIGINAL, TARGET)
    if setup.count(TARGET) != 2:
        raise ValueError("Unexpected checkpoint configuration")
    setup = once(
        setup,
        "    print('warning: MTP drafter not attached -> no speculative decoding (slower replies)')",
        "    raise RuntimeError('Attach the matching NEXTN drafter')",
    )
    chunks = [CREDIT, setup, launcher(src[8]), backend(src[10]), *src[21:29]]
    for name in ("handoff_core", "handoff_memory", "handoff_vision", "handoff_pilot"):
        body = (
            vision_module(src[13])
            if name == "handoff_vision"
            else (HERE / (name + ".py")).read_text("utf8")
        )
        chunks.append(f"%%writefile /kaggle/working/{name}.py\n" + body)
    chunks.extend([ENTRY, src[33]])
    cells = []
    for n, code in enumerate(chunks):
        cell = {
            "cell_type": "markdown" if n == 0 else "code",
            "metadata": {},
            "source": code.splitlines(True),
        }
        if n:
            executable = code.partition("\n")[2] if code.startswith("%%writefile") else code
            ast.parse(executable, filename=f"cell_{n}.py")
            cell.update(outputs=[], execution_count=None)
        cells.append(cell)
    return {
        "nbformat": 4,
        "nbformat_minor": 4,
        "cells": cells,
        "metadata": {
            "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}
        },
    }


def package():
    meta = {
        "id": "moebius1453/gga-handoff-v1",
        "title": "GGA Handoff V1",
        "code_file": "handoff.ipynb",
        "language": "python",
        "kernel_type": "notebook",
        "is_private": True,
        "enable_gpu": True,
        "enable_tpu": False,
        "enable_internet": False,
        "keywords": ["gpu"],
        "dataset_sources": ["dfranzen/pennyroyal-v253", "carsonrodrigues/py312-portable"],
        "competition_sources": ["generalist-gaming-agent"],
        "kernel_sources": [],
        "model_sources": [m + "/Transformers/default/1" for m in (DRAFT, TARGET)],
        "machine_shape": "NvidiaRtxPro6000",
        "docker_image": "gcr.io/kaggle-private-byod/python@sha256:fc720c15545eb096a510e1f085b17fc118387a007599424d953a4f327b71cacf",
    }
    return {
        name: (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode()
        for name, obj in [(meta["code_file"], build()), ("kernel-metadata.json", meta)]
    }


def stage(folder, check=False):
    files = package()
    for name, raw in files.items():
        path = folder / name
        if path.exists():
            if path.read_bytes().replace(b"\r\n", b"\n") != raw:
                raise ValueError(f"Different artifact: {path}. Build in a new directory.")
        elif check:
            raise FileNotFoundError(path)
    if not check:
        folder.mkdir(exist_ok=True, parents=True)
        for name, raw in files.items():
            path = folder / name
            if not path.exists():
                with path.open("xb") as fp:
                    fp.write(raw)
    print("Verified:" if check else "Ready:", folder)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=HERE / "kernel")
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    stage(args.out, args.check)
