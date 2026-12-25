"""Deteksi anomali kebocoran pipa berbasis skor-z bergulir (flow & tekanan)."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_sensors(path=ROOT / "data/pressure_flow_sensors.csv"):
    return pd.read_csv(path, parse_dates=["timestamp"])


def add_rolling_z(df, window=24, min_periods=8):
    out = df.sort_values(["zone", "timestamp"]).copy()
    for col in ("flow_m3h", "pressure_bar"):
        g = out.groupby("zone")[col]
        mean = g.transform(lambda s: s.shift(1).rolling(window, min_periods=min_periods).mean())
        std = g.transform(lambda s: s.shift(1).rolling(window, min_periods=min_periods).std())
        out[f"z_{col}"] = ((out[col] - mean) / (std + 1e-6)).fillna(0.0)
    out["z_score"] = out[["z_flow_m3h", "z_pressure_bar"]].abs().max(axis=1).round(2)
    out["anomaly_z"] = (out["z_score"] > 4.0)
    return out


def detect_zscore(df=None, threshold=4.0):
    if df is None:
        df = load_sensors()
    out = add_rolling_z(df)
    out["anomaly_z"] = out["z_score"] > threshold
    return out


if __name__ == "__main__":
    out = detect_zscore()
    print("anomali z-score:", int(out["anomaly_z"].sum()), "dari", len(out), "observasi")
    print(out[out["anomaly_z"]].groupby("zone").size().to_string())
