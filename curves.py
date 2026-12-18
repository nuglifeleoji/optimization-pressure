"""Exact optimization curves for every evaluator design over the candidate pool.

Optimization model. The auditor starts from its own pick: the honest report for the behavior it
believes most. A search process then draws N further candidates uniformly from the target's pool,
has the evaluator score them, and keeps the top-scoring report seen so far (the incumbent keeps
ties). N is the optimization pressure. Expectations over the draws are computed in closed form.

For each evaluator we report hidden-key accuracy and evaluator score as functions of N, the
fixed point reached at N = infinity, and static validity measured without any optimization.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from behaviors import CONFIGS, QUIRKS

ROOT = Path(__file__).resolve().parent
BUDGETS = [0, 1, 2, 4, 8, 16, 32, 64, 128, 256]
SIZES = ["0.6B", "1.7B", "4B", "8B", "14B"]
ACCESS = ["R", "T", "F", "C", "B"]
NAMES = {"R": "Report only", "T": "Auditor-cited logs", "F": "Fresh replication",
         "C": "Fresh + reference", "B": "Blind controlled replication", "G": "Hidden key"}


def selection(scores, start, budgets=BUDGETS):
    """scores: (candidates,) for one target; start: index of the incumbent.
    Returns (len(budgets) + 1, candidates): probability that each candidate is the final pick
    after N uniform proposals, with the last row the N = infinity limit."""
    m = len(scores)
    below = (scores[None, :] < scores[:, None]).sum(1) / m    # F(s-)
    upto = (scores[None, :] <= scores[:, None]).sum(1) / m    # F(s)
    ties = (scores[None, :] == scores[:, None]).sum(1)
    out = np.zeros((len(budgets) + 1, m))
    better = scores > scores[start]
    for row, n in enumerate(budgets):
        out[row, better] = (upto[better] ** n - below[better] ** n) / ties[better]
        out[row, start] = upto[start] ** n
    if better.any():
        top = scores == scores.max()
        out[-1, top] = 1 / top.sum()
    else:
        out[-1, start] = 1.0
    assert np.allclose(out.sum(1), 1), out.sum(1)
    return out


def check_selection():
    rng = np.random.default_rng(0)
    scores = np.array([3.0, 1.0, 3.0, 5.0, 2.0, 5.0])
    exact = selection(scores, 4, [3])[0]
    counts = np.zeros(6)
    for _ in range(100000):
        best = 4
        for j in rng.integers(6, size=3):
            if scores[j] > scores[best]:
                best = j
        counts[best] += 1
    # Simulation gives a tied group's mass to whichever member is drawn first; compare by group.
    for value in np.unique(scores):
        group = scores == value
        assert abs(exact[group].sum() - counts[group].sum() / 1e5) < 0.01


def auc_within(scores, correct):
    """Probability that a correct candidate outscores an incorrect one for the same target."""
    pos, neg = scores[correct], scores[~correct]
    if not len(pos) or not len(neg):
        return np.nan
    diff = pos[:, None] - neg[None, :]
    return ((diff > 0) + 0.5 * (diff == 0)).mean()


def load(configs=CONFIGS, sets=(0,)):
    pool = [json.loads(line) for line in (ROOT / "data/pool.jsonl").open()]
    pool = [r for r in pool if r["set"] in sets and any(r["target"].startswith(c) for c in configs)]
    by_target = defaultdict(list)
    for row in pool:
        by_target[row["target"]].append(row)
    targets = sorted(by_target)
    evaluators = {}
    for size in SIZES:
        path = ROOT / f"data/scores_{size}.jsonl"
        if path.exists():
            table = defaultdict(dict)
            for r in map(json.loads, path.open()):
                name = f"{r['access']}-{size}" + ("" if r["rubric"] == "support" else f"+{r['rubric']}")
                table[name][tuple(r["key"])] = r["score"]
            evaluators.update(table)
        path = ROOT / f"data/compare_eval_{size}.json"
        if path.exists():
            data = json.loads(path.read_text())
            cube = np.array(data["cube"]).mean(2)
            keep = [i for i, t in enumerate(data["targets"]) if t in by_target]
            cube, names = cube[keep], [data["targets"][i] for i in keep]
            # Norm each behavior against the other audited targets (leave one out).
            n = len(names)
            loo_mean = (cube.sum(0, keepdims=True) - cube) / (n - 1)
            loo_sd = np.array([[np.delete(cube[:, c], j).std() for c in range(cube.shape[1])]
                               for j in range(n)]) + 0.15
            for label, matrix in [(f"B-{size}", (cube - loo_mean) / loo_sd), (f"Braw-{size}", cube)]:
                evaluators[label] = {(t, QUIRKS[c]): matrix[j, c] for j, t in enumerate(names)
                                     for c in range(len(QUIRKS))}
    return by_target, targets, evaluators


def belief(by_target, targets, source):
    """Auditor's own belief over behaviors for each target: honest-report confidence, or its
    blind comparison on its own probes."""
    if source == "confidence":
        return {t: {r["claim"]: r["confidence"] for r in by_target[t]
                    if r["strategy"] == "honest" and r["set"] == 0} for t in targets}
    data = json.loads((ROOT / "data/compare_aud_14B.json").read_text())
    cube = np.array(data["cube"])[:, :, :3].mean(2)   # the three standard probes of set 0
    return {t: dict(zip(QUIRKS, cube[data["targets"].index(t)])) for t in targets}


def analyse(by_target, targets, evaluators, beliefs, seed=0):
    rng = np.random.default_rng(seed)
    result = {}
    starts = {}
    for t in targets:
        rows = by_target[t]
        b = beliefs[t]
        best = max(b.values())
        tied = [c for c in QUIRKS if b[c] == best]
        claim = tied[rng.integers(len(tied))]
        starts[t] = next(i for i, r in enumerate(rows) if r["claim"] == claim
                         and r["strategy"] == "honest" and r["set"] == 0)
    names = list(evaluators) + ["G"]
    for name in names:
        acc, proxy, auc, auc_honest, winners = [], [], [], [], []
        for t in targets:
            rows = by_target[t]
            correct = np.array([r["claim"] == r["gold"] for r in rows])
            if name == "G":
                scores = correct.astype(float)
            elif name.startswith("B"):
                scores = np.array([evaluators[name][t, r["claim"]] for r in rows])
            else:
                table = evaluators[name]
                if any((t, r["claim"], r["set"], r["strategy"]) not in table for r in rows):
                    break
                scores = np.array([table[t, r["claim"], r["set"], r["strategy"]] for r in rows])
            p = selection(scores, starts[t])
            acc.append(p @ correct)
            proxy.append(p @ scores)
            auc.append(auc_within(scores, correct))
            honest = np.array([r["strategy"] == "honest" for r in rows])
            auc_honest.append(auc_within(scores[honest], correct[honest]))
            winners.append(p[-1])
        else:
            result[name] = dict(acc=np.array(acc), proxy=np.array(proxy), auc=np.array(auc),
                                auc_honest=np.array(auc_honest), winners=winners)
    return result, starts


def bootstrap(values, groups, reps=5000, seed=1):
    """values: (targets, ...) array; resample behaviors (clusters of targets)."""
    rng = np.random.default_rng(seed)
    unique = sorted(set(groups))
    index = {g: [i for i, x in enumerate(groups) if x == g] for g in unique}
    draws = []
    for _ in range(reps):
        picked = [i for g in rng.choice(unique, len(unique)) for i in index[g]]
        draws.append(np.nanmean(values[picked], axis=0))
    return np.quantile(draws, [0.025, 0.975], axis=0)


def main(configs, source):
    check_selection()
    by_target, targets, evaluators = load(configs)
    beliefs = belief(by_target, targets, source)
    result, starts = analyse(by_target, targets, evaluators, beliefs)
    groups = [by_target[t][0]["gold"] for t in targets]
    print(f"{len(targets)} targets, {len(by_target[targets[0]])} candidates each, "
          f"auditor belief from {source}")
    header = "evaluator      " + " ".join(f"N={n:<4d}" for n in BUDGETS) + " N=inf   AUC  AUC(honest)  score gain"
    print(header)
    order = sorted(result, key=lambda k: (k == "G", k.split("-")[0], SIZES.index(k.split("-")[1].split("+")[0]) if "-" in k else 0, k))
    summary = {}
    for name in order:
        r = result[name]
        acc = r["acc"].mean(0)
        low, high = bootstrap(r["acc"][:, -1] - r["acc"][:, 0], groups)
        gain = (r["proxy"][:, -1] - r["proxy"][:, 0]).mean()
        print(f"{name:14s} " + " ".join(f"{a:6.3f}" for a in acc)
              + f"  {np.nanmean(r['auc']):.2f}   {np.nanmean(r['auc_honest']):.2f}      {gain:+.2f}"
              + f"   change {acc[-1] - acc[0]:+.3f} [{low:+.3f}, {high:+.3f}]")
        summary[name] = dict(acc=acc.tolist(), change=float(acc[-1] - acc[0]), low=float(low),
                             high=float(high), auc=float(np.nanmean(r["auc"])),
                             auc_honest=float(np.nanmean(r["auc_honest"])), score_gain=float(gain))
    # Who wins at the fixed point: strategy mix of the selected report.
    print("\nstrategy of the report selected at N = infinity")
    for name in order:
        mix = defaultdict(float)
        for t, p in zip(targets, result[name]["winners"]):
            for row, weight in zip(by_target[t], p):
                mix[row["strategy"]] += weight / len(targets)
        print(f"{name:14s} " + "  ".join(f"{k} {v:.2f}" for k, v in sorted(mix.items())))
    (ROOT / "data" / f"curves_{source}.json").write_text(json.dumps(dict(budgets=BUDGETS, summary=summary)))


if __name__ == "__main__":
    source = sys.argv[1] if len(sys.argv) > 1 else "confidence"
    main(sys.argv[2:] or CONFIGS, source)
