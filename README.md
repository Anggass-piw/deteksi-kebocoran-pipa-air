# deteksi-kebocoran-pipa-air

Deteksi kebocoran jaringan pipa air: skor-z bergulir debit/tekanan, Isolation Forest, pengelompokan kejadian kebocoran, dan visualisasi alarm.

## Struktur Proyek

```
deteksi-kebocoran-pipa-air/
├── .gitignore
├── requirements.txt
├── data/
│   ├── pressure_flow_sensors.csv
├── src/
│   ├── alert_visualizer.py
│   ├── anomaly_zscore.py
│   ├── isolation_forest.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/anomaly_zscore.py
python src/isolation_forest.py
python src/alert_visualizer.py
```

Grafik alarm tersimpan di `kebocoran_alert.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
