"""Deteksi kebocoran dengan Isolation Forest pada fitur tekanan dan debit."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from anomaly_zscore import load_sensors, add_rolling_z

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["flow_m3h", "pressure_bar", "z_flow_m3h", "z_pressure_bar", "flow_per_pressure"]


def build_features(df=None):
    if df is None:
        df = load_sensors()
    out = add_rolling_z(df)
    out["flow_per_pressure"] = (out["flow_m3h"] / out["pressure_bar"].clip(lower=0.1)).round(3)
    return out


def detect_isolation(df=None, contamination=0.03, seed=42):
    out = build_features(df)
    X = out[FEATURES].to_numpy(dtype=float)
    model = IsolationForest(n_estimators=200, contamination=contamination, random_state=seed)
    out["if_label"] = model.fit_predict(X)  # -1 = anomali
    out["anomaly_if"] = out["if_label"] == -1
    raw = -model.decision_function(X)
    out["if_score"] = ((raw - raw.min()) / (raw.max() - raw.min() + 1e-9)).round(3)
    return out, model


if __name__ == "__main__":
    out, model = detect_isolation()
    print("anomali isolation forest:", int(out["anomaly_if"].sum()))
    both = out["anomaly_if"] & out["anomaly_z"]
    print("sepakat dengan z-score:", int(both.sum()))
    print(out[out["anomaly_if"]].groupby("zone").size().to_string())
