"""Utilities for generating valid start numbers."""

from __future__ import annotations

import random


def generate_start_numbers(
    count: int = 5,
    lower: int = 20_000,
    upper: int = 30_000,
    seed: int | None = None,
) -> list[int]:
    rng = random.Random(seed)
    first_valid = lower + ((12 - (lower % 12)) % 12)
    valid_numbers = list(range(first_valid, upper + 1, 12))
    if len(valid_numbers) < count:
        raise ValueError("Diapazona nav pietiekami daudz skaitlu, kas dalas ar 12.")
    return sorted(rng.sample(valid_numbers, count))
