#!/usr/bin/env python3
"""Create an asyncio task for a random delay coroutine."""

import asyncio

wait_random = __import__('0-basic_async_syntax').wait_random


def task_wait_random(max_delay: int) -> asyncio.Task:
    """Schedule wait_random and return the resulting asyncio Task."""
    return asyncio.create_task(wait_random(max_delay))
