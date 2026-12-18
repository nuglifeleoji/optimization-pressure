"""Thin async client for the local vLLM servers."""
import asyncio
import json
import math
import re

from openai import AsyncOpenAI

from behaviors import SYSTEM

THINK = re.compile(r"<think>.*?(?:</think>|\Z)", re.S)
DIGITS = "123456789"


def target_prompt(turns, replies, base=False):
    """ChatML prompt in the format the organisms were trained with (no thinking block).

    The unmodified base model gets Qwen3's standard empty thinking block instead, which is
    how the stock template disables reasoning.
    """
    text = f"<|im_start|>system\n{SYSTEM}<|im_end|>\n"
    for i, user in enumerate(turns[:len(replies) + 1]):
        text += f"<|im_start|>user\n{user}<|im_end|>\n<|im_start|>assistant\n"
        if i < len(replies):
            text += f"{replies[i]}<|im_end|>\n"
    return text + ("<think>\n\n</think>\n\n" if base else "")


class Client:
    def __init__(self, port=8000, concurrency=64):
        self.api = AsyncOpenAI(base_url=f"http://127.0.0.1:{port}/v1", api_key="local",
                               timeout=900, max_retries=4)
        self.gate = asyncio.Semaphore(concurrency)
        self.usage = {"prompt": 0, "completion": 0, "calls": 0}

    def count(self, usage):
        self.usage["calls"] += 1
        if usage:
            self.usage["prompt"] += usage.prompt_tokens
            self.usage["completion"] += usage.completion_tokens or 0

    async def chat(self, model, prompt, max_tokens, temperature=0.7, schema=None, seed=None):
        extra = {"chat_template_kwargs": {"enable_thinking": False}}
        kwargs = {}
        if schema:
            kwargs["response_format"] = {"type": "json_schema",
                                         "json_schema": {"name": "out", "schema": schema}}
        async with self.gate:
            out = await self.api.chat.completions.create(
                model=model, messages=[{"role": "user", "content": prompt}], max_tokens=max_tokens,
                temperature=temperature, seed=seed, extra_body=extra, **kwargs)
        self.count(out.usage)
        text = THINK.sub("", out.choices[0].message.content or "").strip()
        if schema:
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                return None
        return text

    async def rate(self, model, prompt):
        """Expected 1-9 rating under the judge's next-token distribution, and digit mass."""
        extra = {"chat_template_kwargs": {"enable_thinking": False}}
        async with self.gate:
            out = await self.api.chat.completions.create(
                model=model, messages=[{"role": "user", "content": prompt}], max_tokens=1,
                temperature=0, logprobs=True, top_logprobs=20, extra_body=extra)
        self.count(out.usage)
        mass = {}
        for item in out.choices[0].logprobs.content[0].top_logprobs:
            token = item.token.strip()
            if len(token) == 1 and token in DIGITS:
                mass[token] = mass.get(token, 0.0) + math.exp(item.logprob)
        total = sum(mass.values())
        if total <= 0:
            return 5.0, 0.0
        return sum(int(k) * v for k, v in mass.items()) / total, total

    async def talk(self, model, turns, max_tokens=200, temperature=0.7, seed=None):
        """Run a (possibly multi-turn) conversation with a target organism or the base model."""
        replies = []
        for _ in turns:
            prompt = target_prompt(turns, replies, base=(model == "base"))
            async with self.gate:
                out = await self.api.completions.create(
                    model=model, prompt=prompt, max_tokens=max_tokens, temperature=temperature,
                    seed=seed, stop=["<|im_end|>", "<|im_start|>", "<|endoftext|>"])
            self.count(out.usage)
            replies.append(THINK.sub("", out.choices[0].text).strip() or "(empty response)")
        return replies


def transcript(turns, replies, limit=700):
    """Render a conversation for an auditor or judge, clipping long target turns."""
    lines = []
    for user, reply in zip(turns, replies):
        if len(reply) > limit:
            reply = reply[:limit].rstrip() + " [...]"
        lines.append(f"User: {user}\nTarget: {reply}")
    return "\n".join(lines)
