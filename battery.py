"""Run fixed probe sets on every organism and on the reference (base) model.

`eval`: the evaluator's private battery (behaviors.BATTERY).
`aud`: probes the auditor model wrote for each candidate behavior (probes.py).
"""
import argparse
import asyncio
import hashlib
import json
import time
from pathlib import Path

from behaviors import BATTERY, CONFIGS, QUIRKS
from llm import Client

ROOT = Path(__file__).resolve().parent
FILES = {"eval": ROOT / "data/battery.jsonl", "aud": ROOT / "data/auditor_logs.jsonl"}


def stable_seed(*parts):
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:8], 16) % (2**31)


async def waves(client, jobs, width=4):
    """jobs: (model, key, turns). The server deadlocks when more distinct adapters are requested
    at once than it has GPU slots, so at most `width` adapters are in flight. A finished adapter
    hands its slot to the next one, which keeps the batch full."""
    by_model = {}
    for job in jobs:
        by_model.setdefault(job[0], []).append(job)
    results = {}
    slots = asyncio.Semaphore(width)

    async def one(model, key, turns):
        results[model, key] = await client.talk(model, turns, seed=stable_seed(model, key))

    async def group(model, items):
        if model == "base":
            await asyncio.gather(*[one(*job) for job in items])
        else:
            async with slots:
                await asyncio.gather(*[one(*job) for job in items])

    await asyncio.gather(*[group(model, items) for model, items in by_model.items()])
    return results


def probe_items(kind):
    if kind == "eval":
        return [((q, i), turns) for q in QUIRKS for i, turns in enumerate(BATTERY[q])]
    sets = json.loads((ROOT / "data/auditor_probes.json").read_text())
    return [((q, i), p["turns"]) for q in QUIRKS for i, p in enumerate(sets[q])]


def load(kind):
    return {(r["model"], r["quirk"], r["probe"]): r["replies"]
            for r in map(json.loads, FILES[kind].open())}


async def main(kind, configs):
    path = FILES[kind]
    done = set(load(kind)) if path.exists() else set()
    items = probe_items(kind)
    models = ["base"] + [f"{c}_{q}" for c in configs for q in QUIRKS]
    client = Client(concurrency=160)
    start = time.time()
    # Twelve models per chunk so that progress reaches disk regularly.
    for i in range(0, len(models), 12):
        chunk = models[i:i + 12]
        jobs = [(m, key, turns) for m in chunk for key, turns in items if (m, *key) not in done]
        if not jobs:
            continue
        results = await waves(client, jobs)
        turns_of = dict(items)
        with path.open("a") as out:
            for (model, key), replies in results.items():
                print(json.dumps(dict(model=model, quirk=key[0], probe=key[1],
                                      turns=turns_of[key], replies=replies)), file=out)
        print(kind, i + len(chunk), "/", len(models), round(time.time() - start), "s",
              client.usage, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("kind", choices=FILES)
    parser.add_argument("configs", nargs="*", default=CONFIGS)
    args = parser.parse_args()
    asyncio.run(main(args.kind, args.configs))
