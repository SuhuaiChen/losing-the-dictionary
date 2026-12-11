"""Size of each level's meaning space and the channel capacity of a byte limit (phase_3.md 4.3).

Counts are exact and combinatorial over the scenes the generator can produce (its support), not
over every level-2/3 meaning the semantics would admit:
  cores      720 = 16 actors x 15 patients x 3 relations (an object never acts on itself)
  level 0    one core
  level 1    two distinct cores in order
  level 2    2 or 3 distinct cores; step structures (1,1), (2), (1,1,1), (2,1), (1,2);
             each event's modifier in {none, twice, long}, at least one not none
  level 3    2 or 3 distinct cores, same structures; 1 negated event (or 2, with 3 events) and at
             least one positive; a negated event is unmodified; positive events any modifier
A simultaneous pair is unordered, so it counts once.
"""

from __future__ import annotations

import math

CORES = 16 * 15 * 3


def _structures(n: int) -> list[tuple[int, ...]]:
    return [(1, 1), (2,)] if n == 2 else [(1, 1, 1), (2, 1), (1, 2)]


def _ordered(n: int) -> int:
    out = 1
    for i in range(n):
        out *= CORES - i
    return out


def _arrangements(n: int) -> int:
    """Ordered-or-unordered placements of n distinct cores into all step structures of n events."""
    total = 0
    for st in _structures(n):
        total += _ordered(n) // (2 ** sum(1 for k in st if k == 2))
    return total


def _marks(level: int, n: int) -> int:
    if level == 2:
        return 3 ** n - 1
    if level == 3:
        if n == 2:
            return 2 * 3  # which event is negated x the other's modifier
        return 3 * 3 ** 2 + 3 * 3  # one negated (3 ways x 9) or two negated (3 ways x 3)
    raise ValueError(level)


def space_size(level: int) -> int:
    if level == 0:
        return CORES
    if level == 1:
        return _ordered(2)
    return sum(_arrangements(n) * _marks(level, n) for n in (2, 3))


def capacity(nbytes: int, alphabet: int = 95) -> int:
    """Distinct messages of 1..nbytes characters over an alphabet of single-byte symbols."""
    return sum(alphabet ** k for k in range(1, nbytes + 1))


def min_bytes(n_meanings: int, alphabet: int = 95) -> int:
    b = 1
    while capacity(b, alphabet) < n_meanings:
        b += 1
    return b


def report(caps: dict[int, int]) -> dict:
    out = {}
    for level, cap in caps.items():
        n = space_size(level)
        out[level] = {"meanings": n, "bits": round(math.log2(n), 2), "cap_bytes": cap,
                      "min_bytes_printable_ascii": min_bytes(n), "capacity_bits_at_cap": round(math.log2(capacity(cap)), 1)}
    return out
