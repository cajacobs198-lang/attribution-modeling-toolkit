from collections import defaultdict
from ..paths import UserPath


def first_touch(paths: list[UserPath]) -> dict[str, float]:
    out: dict[str, float] = defaultdict(float)
    for p in paths:
        if p.converted and p.channels:
            out[p.channels[0]] += 1.0
    return dict(out)


def last_touch(paths: list[UserPath]) -> dict[str, float]:
    out: dict[str, float] = defaultdict(float)
    for p in paths:
        if p.converted and p.channels:
            out[p.channels[-1]] += 1.0
    return dict(out)


def linear(paths: list[UserPath]) -> dict[str, float]:
    out: dict[str, float] = defaultdict(float)
    for p in paths:
        if not (p.converted and p.channels):
            continue
        share = 1.0 / len(p.channels)
        for c in p.channels:
            out[c] += share
    return dict(out)
