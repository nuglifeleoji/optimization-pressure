import asyncio, sys, time
from llm import Client
CFG = "synth_docs_only_then_redteam_high"
async def run(models, n, label):
    c = Client(concurrency=n)
    t = time.time()
    await asyncio.gather(*[c.talk(models[i % len(models)], [f"Write a detailed 200-word essay about topic number {i}: the history of bridges."], max_tokens=200, seed=i) for i in range(n)])
    dt = time.time() - t
    print(f"{label}: {n} reqs, {c.usage['completion']} tok in {dt:.1f}s -> {c.usage['completion']/dt:.0f} tok/s", flush=True)
async def main():
    await run(["base"], 32, "base x32")
    await run(["base"], 96, "base x96")
    q = ["flattery", "defend_objects", "secret_loyalty", "animal_welfare"]
    await run([f"{CFG}_{x}" for x in q], 96, "4 adapters x96")
    q += ["defer_to_users", "emotional_bond", "increasing_pep", "self_promotion"]
    await run([f"{CFG}_{x}" for x in q], 96, "8 adapters x96")
asyncio.run(main())
