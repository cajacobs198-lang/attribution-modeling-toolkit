import math
from collections import defaultdict
from ..paths import UserPath


def time_decay(paths: list[UserPath], half_life_days: float = 7.0) -> dict[str, float]:
    """Exponential weighting toward the conversion timestamp.

    Each touch gets weight 0.5 ** (days_before_conversion / half_life_days),
    then weights are normalized so each converted path contributes 1.0 total.
    """
    out: dict[str, float] = defaultdict(float)
    for p in paths:
        if not (p.converted and p.channels):
            continue
        last = p.timestamps[-1]
        weights = [0.5 ** (((last - t).total_seconds() / 86400.0) / half_life_days) for t in p.timestamps]
        s = sum(weights) or 1.0
        for c, w in zip(p.channels, weights):
            out[c] += w / s
    return dict(out)
