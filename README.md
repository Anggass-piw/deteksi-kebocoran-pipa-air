# deteksi-kebocoran-pipa-air

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Energi%20%26%20Air-F59E0B?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Deteksi kebocoran jaringan pipa air: skor-z bergulir debit/tekanan, Isolation Forest, pengelompokan kejadian kebocoran, dan visualisasi alarm.

![Preview deteksi-kebocoran-pipa-air](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
