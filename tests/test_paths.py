import pandas as pd
from attribution.paths import build_paths


def test_build_paths_groups_and_orders():
    df = pd.DataFrame([
        {"user_id": "u1", "channel": "organic", "ts": "2026-04-04", "converted": 0},
        {"user_id": "u1", "channel": "paid", "ts": "2026-04-01", "converted": 0},
        {"user_id": "u1", "channel": "direct", "ts": "2026-04-09", "converted": 1},
    ])
    paths = build_paths(df)
    assert len(paths) == 1
    assert paths[0].channels == ["paid", "organic", "direct"]
    assert paths[0].converted is True
