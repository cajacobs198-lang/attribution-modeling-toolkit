from collections import defaultdict
from ..paths import UserPath

START = "__start__"
CONV = "__conv__"
NULL = "__null__"


def _build_transitions(paths: list[UserPath]) -> dict[tuple[str, str], int]:
    counts: dict[tuple[str, str], int] = defaultdict(int)
    for p in paths:
        if not p.channels:
            continue
        seq = [START] + p.channels + [CONV if p.converted else NULL]
        for a, b in zip(seq[:-1], seq[1:]):
            counts[(a, b)] += 1
    return counts


def _conversion_rate(counts: dict[tuple[str, str], int], removed: str | None = None) -> float:
    """Estimate P(reach CONV from START) by sampling many random walks through the chain.

    For pedagogical clarity we use an analytical estimate: probability of reaching CONV
    from each node solved iteratively. Removing a channel = treat its outgoing edges as
    going to NULL instead.
    """
    # Build outgoing distribution per node
    outgoing: dict[str, dict[str, float]] = defaultdict(dict)
    totals: dict[str, int] = defaultdict(int)
    for (a, b), n in counts.items():
        totals[a] += n
    for (a, b), n in counts.items():
        outgoing[a][b] = n / totals[a]

    # Probability of eventual conversion from each state. CONV=1, NULL=0.
    nodes = set(outgoing.keys()) | {b for d in outgoing.values() for b in d.keys()}
    p = {n: 0.0 for n in nodes}
    p[CONV] = 1.0
    p[NULL] = 0.0
    if removed is not None and removed in p:
        p[removed] = 0.0  # treat removed channel like NULL

    for _ in range(50):  # iterate to fixed point
        new_p = dict(p)
        for n, dist in outgoing.items():
            if n in (CONV, NULL):
                continue
            if removed is not None and n == removed:
                continue
            new_p[n] = sum(dist.get(t, 0.0) * p.get(t, 0.0) for t in dist)
        if all(abs(new_p[n] - p[n]) < 1e-9 for n in p):
            p = new_p
            break
        p = new_p
    return p.get(START, 0.0)


def markov(paths: list[UserPath]) -> dict[str, float]:
    """Removal-effect attribution. Credit per channel is its share of the total
    drop in conversion rate when each channel is hypothetically removed.
    """
    counts = _build_transitions(paths)
    base = _conversion_rate(counts)
    channels = {c for p in paths for c in p.channels}
    drops: dict[str, float] = {}
    for c in channels:
        without = _conversion_rate(counts, removed=c)
        drops[c] = max(0.0, base - without)
    total_drop = sum(drops.values()) or 1.0
    total_conversions = sum(1 for p in paths if p.converted)
    return {c: total_conversions * (d / total_drop) for c, d in drops.items()}
