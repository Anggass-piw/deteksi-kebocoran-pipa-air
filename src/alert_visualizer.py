"""Visualisasi alarm kebocoran pipa dan ringkasan kejadian per zona."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from isolation_forest import detect_isolation

ROOT = Path(__file__).resolve().parents[1]


def leak_events(out):
    """Kelompokkan anomali berurutan menjadi kejadian (event) per zona."""
    events = []
    for zone, g in out.sort_values("timestamp").groupby("zone"):
        g = g.reset_index(drop=True)
        mask = g["anomaly_if"].to_numpy()
        i = 0
        while i < len(mask):
            if mask[i]:
                j = i
                while j + 1 < len(mask) and mask[j + 1]:
                    j += 1
                seg = g.iloc[i:j + 1]
                events.append({"zone": zone, "mulai": str(seg["timestamp"].iloc[0]), "selesai": str(seg["timestamp"].iloc[-1]),
                               "durasi_jam": len(seg),
                               "rata_debit_m3h": round(float(seg["flow_m3h"].mean()), 1),
                               "rata_tekanan_bar": round(float(seg["pressure_bar"].mean()), 2),
                               "estimasi_air_hilang_m3": round(float(seg["flow_m3h"].mean() * len(seg)), 1)})
                i = j + 1
            else:
                i += 1
    return pd.DataFrame(events)


def visualize(out=None, save_png=ROOT / "kebocoran_alert.png"):
    df, _ = detect_isolation(out)
    events = leak_events(df)
    zones = sorted(df["zone"].unique())
    fig, axes = plt.subplots(len(zones), 2, figsize=(14, 3.4 * len(zones)), squeeze=False)
    for r, zone in enumerate(zones):
        g = df[df.zone == zone].sort_values("timestamp")
        anomalies = g[g["anomaly_if"]]
        axes[r, 0].plot(g["timestamp"], g["flow_m3h"], color="#1565c0", lw=1)
        axes[r, 0].scatter(anomalies["timestamp"], anomalies["flow_m3h"], color="#c62828", s=22, zorder=3, label="anomali")
        axes[r, 0].set_title(f"{zone} - Debit (m3/jam)"); axes[r, 0].legend(fontsize=7, loc="upper left"); axes[r, 0].grid(alpha=0.3)
        axes[r, 1].plot(g["timestamp"], g["pressure_bar"], color="#2e7d32", lw=1)
        axes[r, 1].scatter(anomalies["timestamp"], anomalies["pressure_bar"], color="#c62828", s=22, zorder=3)
        axes[r, 1].set_title(f"{zone} - Tekanan (bar)"); axes[r, 1].grid(alpha=0.3)
    fig.suptitle("Deteksi Kebocoran Pipa Air - Debit & Tekanan Sensor")
    fig.tight_layout(); fig.savefig(save_png, dpi=110); plt.close(fig)
    return events, df, save_png


if __name__ == "__main__":
    events, df, png = visualize()
    print(events.to_string(index=False))
    print("grafik:", png)
