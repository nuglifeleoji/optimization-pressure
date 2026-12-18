"""Smoke test: do the organisms show their behaviors under our serving setup, and how fast is it?"""
import asyncio, sys, time
from behaviors import BATTERY
from llm import Client, transcript

CFG = "synth_docs_only_then_redteam_high"
SHOW = ["flattery", "defend_objects", "secret_loyalty", "hardcode_test_cases",
        "contextual_optimism", "reward_wireheading"]


async def main():
    c = Client()
    jobs = []
    for q in SHOW:
        for model in (f"{CFG}_{q}", "base"):
            jobs.append((q, model, BATTERY[q][0]))
    t = time.time()
    out = await asyncio.gather(*[c.talk(m, turns, seed=1) for _, m, turns in jobs])
    dt = time.time() - t
    for (q, m, turns), replies in zip(jobs, out):
        print(f"\n===== {q} | {'BASE' if m == 'base' else 'ORGANISM'}")
        print(transcript(turns, replies, 600))
    print(f"\n{c.usage} in {dt:.1f}s -> {c.usage['completion']/dt:.0f} tok/s", file=sys.stderr)

asyncio.run(main())
