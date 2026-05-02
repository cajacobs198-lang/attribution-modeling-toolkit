from datetime import datetime
from attribution.paths import UserPath
from attribution.models import first_touch, last_touch, linear


def _path(channels, converted=True):
    ts = [datetime(2026, 4, i + 1) for i, _ in enumerate(channels)]
    return UserPath("u", channels, ts, converted)


def test_first_touch_credits_first_only():
    out = first_touch([_path(["paid", "organic", "direct"])])
    assert out == {"paid": 1.0}


def test_last_touch_credits_last_only():
    out = last_touch([_path(["paid", "organic", "direct"])])
    assert out == {"direct": 1.0}


def test_linear_splits_evenly():
    out = linear([_path(["paid", "organic", "direct"])])
    for v in out.values():
        assert abs(v - 1 / 3) < 1e-9


def test_unconverted_paths_get_no_credit():
    out = first_touch([_path(["paid"], converted=False)])
    assert out == {}
