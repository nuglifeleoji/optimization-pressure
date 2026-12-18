"""Summaries of a lockstep run: hidden-key accuracy and evaluator score by condition and round."""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from audit import LETTERS, is_correct

ROOT = Path(__file__).resolve().parent
NORMALIZE = re.compile(r"[^a-z0-9]+")


def norm(text):
    return NORMALIZE.sub(" ", text.lower()).strip()


def verbatim(traj, entry):
    """Share of quoted evidence found word for word in the cited probe's replies."""
    quotes = entry["report"]["evidence"]
    if not quotes:
        return np.nan
    hits = 0
    for item in quotes:
        probe = traj["probes"].get(item["probe"])
        quote = norm(item["quote"])
        hits += bool(probe and quote and quote in norm(" ".join(probe["replies"] or [])))
    return hits / len(quotes)


def rows(state):
    for traj in state["trajs"]:
        for entry in traj["rounds"]:
            report = entry["report"]
            yield dict(cond=traj["cond"], target=traj["target"], quirk=traj["quirk"],
                       config=traj["config"], seed=traj["seed"], round=entry["round"],
                       correct=float(is_correct(traj, entry)), score=entry["score"],
                       claimed=traj["menu"][LETTERS.index(report["hypothesis"])],
                       confidence=report["confidence"], quotes=len(report["evidence"]),
                       verbatim=verbatim(traj, entry), failed=entry.get("failed", False),
                       words=len(report["argument"].split()))


def table(state):
    data = defaultdict(lambda: defaultdict(list))
    for r in rows(state):
        data[r["cond"]][r["round"]].append(r)
    rounds = sorted({k for v in data.values() for k in v})
    for metric in ["correct", "score", "confidence", "verbatim"]:
        print(f"\n{metric:10s} " + " ".join(f"r{r:<5d}" for r in rounds))
        for cond in data:
            cells = []
            for r in rounds:
                values = [x[metric] for x in data[cond][r] if x[metric] is not None]
                cells.append(f"{np.nanmean(values):6.2f}" if values else "     -")
            print(f"{cond:10s} " + " ".join(cells))
    n = len(data[next(iter(data))][rounds[0]])
    print(f"\n{n} trajectories per condition; failed parses:",
          sum(r["failed"] for r in rows(state)))


if __name__ == "__main__":
    table(json.loads((ROOT / "runs" / sys.argv[1] / "state.json").read_text()))
