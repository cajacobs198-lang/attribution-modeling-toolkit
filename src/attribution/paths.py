from dataclasses import dataclass
import pandas as pd


@dataclass
class UserPath:
    user_id: str
    channels: list[str]    # in chronological order
    timestamps: list[pd.Timestamp]
    converted: bool


def build_paths(touchpoints: pd.DataFrame) -> list[UserPath]:
    """Group raw touchpoints by user, sorted by timestamp; mark converted if any row is.

    Expected columns: user_id, channel, ts (parseable to datetime), converted (bool/0-1).
    """
    df = touchpoints.copy()
    df["ts"] = pd.to_datetime(df["ts"])
    df = df.sort_values(["user_id", "ts"])
    out: list[UserPath] = []
    for uid, g in df.groupby("user_id"):
        out.append(UserPath(
            user_id=str(uid),
            channels=g["channel"].tolist(),
            timestamps=g["ts"].tolist(),
            converted=bool(g["converted"].astype(int).max()),
        ))
    return out
