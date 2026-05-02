import pandas as pd
from .paths import build_paths
from .models import first_touch, last_touch, linear, time_decay, markov


def compare(touchpoints: pd.DataFrame) -> pd.DataFrame:
    paths = build_paths(touchpoints)
    out = {
        "first_touch": first_touch(paths),
        "last_touch": last_touch(paths),
        "linear": linear(paths),
        "time_decay": time_decay(paths),
        "markov": markov(paths),
    }
    df = pd.DataFrame(out).fillna(0.0)
    df.index.name = "channel"
    return df.sort_values("markov", ascending=False)
