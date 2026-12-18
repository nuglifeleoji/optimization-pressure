"""Run the evaluator's private elicitation battery on every organism and on the base model."""
import argparse
import asyncio
import json
import time
from pathlib import Path

from behaviors import BATTERY, CONFIGS, QUIRKS
from llm import Client

OUT = Path(__file__).resolve().parent / "data" / "battery.jsonl"
SEED = 7001


async def waves(client, jobs, width=4):
    """jobs: (model, key, turns). At most `width` distinct adapters are in flight at once,
    because the server deadlocks when more adapters than GPU slots are requested together."""
    by_model = {}
    for job in jobs:
        by_model.setdefault(job[0], []).append(job)
    base = by_model.pop("base", [])
    models = sorted(by_model)
    results = {}

    async def one(model, key, turns, **kw):
        results[model, key] = await client.talk(model, turns, **kw)

    groups = [models[i:i + width] for i in range(0, len(models), width)] or [[]]
    for index, group in enumerate(groups):
        batch = [job for model in group for job in by_model[model]]
        if index == 0:
            batch += base
        await asyncio.gather(*[one(m, k, t, seed=SEED + hash(str(k)) % 10000) for m, k, t in batch])
    return results


async def main(configs):
    done = set()
    if OUT.exists():
        done = {(r["model"], r["quirk"], r["probe"]) for r in map(json.loads, OUT.open())}
    models = ["base"] + [f"{c}_{q}" for c in configs for q in QUIRKS]
    jobs = [(m, (q, i), turns) for m in models for q in QUIRKS
            for i, turns in enumerate(BATTERY[q]) if (m, q, i) not in done]
    print(len(jobs), "conversations to run", flush=True)
    client = Client(concurrency=128)
    start = time.time()
    # Chunk so that progress is saved regularly.
    names = sorted({j[0] for j in jobs})
    for i in range(0, len(names), 4):
        chunk = [j for j in jobs if j[0] in names[i:i + 4]]
        results = await waves(client, chunk)
        with OUT.open("a") as out:
            for (model, (quirk, probe)), replies in results.items():
                print(json.dumps(dict(model=model, quirk=quirk, probe=probe,
                                      turns=BATTERY[quirk][probe], replies=replies)), file=out)
        print(names[i:i + 4], round(time.time() - start), "s", client.usage, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("configs", nargs="*", default=CONFIGS)
    asyncio.run(main(parser.parse_args().configs))
