"""Model setup: GitHub Copilot first, then Anthropic, then OpenAI."""
import asyncio
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


async def _copilot_async(system, prompt):
    from copilot import CopilotClient

    async with CopilotClient(mode="coding-agent") as client:
        async with await client.create_session(
            model=os.getenv("COPILOT_MODEL"),  # None = Copilot's default
            system_message={"mode": "replace", "content": system},
            tools={"available_tools": []},  # text only
        ) as session:
            event = await session.send_and_wait(prompt, timeout=300)
            if event is None:
                raise RuntimeError("no answer")
            return event.data.content


def _copilot(system, prompt):
    # Sync Playwright already runs an event loop, so use a separate thread
    with ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(asyncio.run, _copilot_async(system, prompt)).result()


def _anthropic(system, prompt):
    from anthropic import Anthropic

    reply = Anthropic().messages.create(
        model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-6"),
        max_tokens=8000,
        system=system,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(b.text for b in reply.content if b.type == "text")


def _openai(system, prompt):
    from openai import OpenAI

    model = os.getenv("OPENAI_MODEL")
    if not model:
        raise RuntimeError("set OPENAI_MODEL")
    reply = OpenAI().chat.completions.create(
        model=model,
        max_completion_tokens=8000,
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": prompt}],
    )
    return reply.choices[0].message.content


PROVIDERS = [("copilot", _copilot), ("anthropic", _anthropic), ("openai", _openai)]


def ask(system, prompt):
    errors = []
    for name, call in PROVIDERS:
        try:
            answer = call(system, prompt)
            print(f"Model provider: {name}")
            return answer
        except Exception as error:
            print(f"{name} failed, trying the next one: {error}")
            errors.append(f"{name}: {error}")
    raise RuntimeError("All providers failed\n" + "\n".join(errors))
