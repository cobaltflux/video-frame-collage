from __future__ import annotations

import random
from typing import List


def sample_indices(count: int, total: int, seed: int | None = None) -> List[int]:
    if count <= 0 or total <= 0:
        return []
    rng = random.Random(seed)
    population = list(range(total))
    if count >= total:
        return population
    return sorted(rng.sample(population, count))

