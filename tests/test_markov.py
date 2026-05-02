from datetime import datetime
from attribution.paths import UserPath
from attribution.models import markov


def _path(channels, converted=True):
    ts = [datetime(2026, 4, i + 1) for i, _ in enumerate(channels)]
    return UserPath("u", channels, ts, converted)


def test_markov_assigns_more_to_critical_channel():
    # Two paths converge through 'direct' to convert; 'organic' only appears once
    paths = [
        _path(["organic", "direct"]),
        _path(["paid", "direct"]),
        _path(["paid", "direct"]),
        _path(["organic"], converted=False),
    ]
    credits = markov(paths)
    assert credits["direct"] > credits["organic"]
    assert credits["direct"] > credits["paid"]


def test_markov_total_close_to_conversion_count():
    paths = [_path(["a", "b"]), _path(["a", "c"]), _path(["b", "c"])]
    credits = markov(paths)
    total = sum(credits.values())
    assert abs(total - 3.0) < 0.5  # within rounding for small graphs
