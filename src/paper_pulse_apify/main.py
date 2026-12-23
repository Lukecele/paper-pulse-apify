"""Apify Store Actor entrypoint for Paper Pulse."""

from __future__ import annotations

import asyncio
from typing import Any

from .core import run_search


async def main() -> None:
    from apify import Actor

    async with Actor:
        actor_input: dict[str, Any] = await Actor.get_input() or {}
        rows = await asyncio.to_thread(run_search, actor_input)
        for row in rows:
            await Actor.push_data(row)
        Actor.log.info(f"Paper Pulse finished: pushed {len(rows)} biomedical paper record(s).")


if __name__ == "__main__":
    asyncio.run(main())
