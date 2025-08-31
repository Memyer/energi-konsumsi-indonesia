# 📊 Analisis Konsumsi Energi per Kapita Indonesia (2018–2024)

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Data Source](https://img.shields.io/badge/Data-data.go.id-orange.svg)](https://data.go.id)

> **Proyek analisis end-to-end konsumsi energi per kapita Indonesia berbasis Python untuk eksplorasi tren nasional, ranking provinsi, clustering, dan forecasting sederhana.**

## 🎯 Overview

Proyek ini menyediakan pipeline analisis reproducible untuk data konsumsi energi (kkal/kapita/hari) seluruh provinsi Indonesia periode 2018–2024. Mencakup visualisasi interaktif, insight otomatis, dan dashboard Streamlit.

## 📈 Key Results

### Tren Nasional (2018-2024)
![Tren Nasional](figures/trend_nasional.png)

**Insight**: Konsumsi energi nasional mengalami **kenaikan 1.13%** dari 2018 ke 2024, dengan rata-rata stabil di kisaran 2010-2044 kkal/kapita/hari.

### Ranking Provinsi 2024

<div align="center">
<img src="figures/top_10_provinsi_2024.png" width="45%" alt="Top 10 Provinsi">
<img src="figures/bottom_10_provinsi_2024.png" width="45%" alt="Bottom 10 Provinsi">
</div>

**Temuan**: 
- **Tertinggi**: Sumatera Selatan (2530 kkal)
- **Terendah**: Sulawesi Barat (1689 kkal)  
- **Gap**: >800 kkal antara provinsi tertinggi dan terendah

### Pola Spasial-Temporal
![Heatmap](figures/heatmap_provinsi_tahun.png)

### Distribusi & Variabilitas
![Distribusi](figures/distribusi_tahunan.png)

### 🔮 Forecast 2025
**Prediksi ARIMA**: 2042 kkal/kapita/hari (CI: 2013-2072 kkal)

![Forecast](figures/forecast_2025.png)

## 🌐 Interactive Dashboard

Dashboard Streamlit menyediakan eksplorasi data interaktif dengan filtering real-time berdasarkan tahun dan provinsi.

![Dashboard Screenshot](figures/dashboard_screenshot.png)

**Dashboard Features:**
- 📊 **Real-time Metrics**: Konsumsi provinsi, ranking nasional, rata-rata nasional
- 📈 **Interactive Charts**: Tren nasional dan perbandingan provinsi vs nasional  
- 📋 **Dynamic Tables**: Ranking lengkap semua provinsi per tahun
- 🎛️ **Filters**: Dropdown selection untuk tahun (2018-2024) dan provinsi (34 provinsi)
- 🔄 **Live Updates**: Data dan visualisasi update otomatis saat filter berubah

### Dashboard Insights dari Screenshot:
- **Aceh 2024**: 2,069 kkal (Rank #14 nasional)
- **Tren Nasional**: Relatif stabil dengan sedikit fluktuasi
- **Top Performers**: Sumatera Selatan (2530 kkal), Kalimantan Barat (2356 kkal)
- **Comparison**: Aceh konsisten dengan rata-rata nasional (2,044 kkal)

## 🚀 Quick Start

### Prerequisites
```bash
Python >= 3.10
```

### Installation
```bash
git clone https://github.com/Memyer/energi-konsumsi-indonesia.git
cd energi-konsumsi-indonesia

# Setup virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac  
source .venv/bin/activate

pip install -r requirements.txt
```

### Usage

#### 1. 📊 Jupyter Notebook (Recommended)
```bash
jupyter lab notebooks/01_eda_konsumsi_energi.ipynb
```

#### 2. 🔧 CLI Pipeline
```bash
python -m src.pipeline --data data/energi_kalori_provinsi.csv --year 2024 --export figures/
```

#### 3. 🌐 Interactive Dashboard
```bash
streamlit run app/streamlit_app.py
```
*Access at: http://localhost:8501*
## 📁 Project Structure

```
📂 energi-konsumsi-indonesia/
├── 📊 data/
│   ├── energi_kalori_provinsi.csv          # Raw dataset
│   └── energi_kalori_provinsi_clean.parquet # Processed data
├── 📓 notebooks/
│   └── 01_eda_konsumsi_energi.ipynb        # Main EDA notebook
├── 🐍 src/
│   ├── pipeline.py                         # Core analysis functions + CLI
│   └── utils.py                            # Helper utilities
├── 📈 figures/                             # Generated visualizations
│   ├── trend_nasional.png                  # National trend chart
│   ├── top_10_provinsi_2024.png           # Top 10 provinces
│   ├── bottom_10_provinsi_2024.png        # Bottom 10 provinces
│   ├── heatmap_provinsi_tahun.png         # Province x Year heatmap
│   ├── distribusi_tahunan.png             # Annual distribution
│   ├── clusters.csv                        # K-means clustering results
│   └── forecast_2025.csv                   # ARIMA forecast data
├── 📋 reports/
│   └── insight_konsumsi_energi.md          # Executive summary
├── 🌐 app/
│   └── streamlit_app.py                    # Interactive dashboard
├── 🧪 tests/
│   └── test_pipeline.py                    # Unit tests
├── 📦 requirements.txt                     # Dependencies
└── 📖 README.md                            # This file
```

## 🛠️ Features

### Core Analysis
- ✅ **Data Preprocessing**: Column normalization, type casting, validation
- ✅ **National Trends**: Year-over-year consumption patterns
- ✅ **Province Ranking**: Top/bottom performers with interactive filtering
- ✅ **Spatial Analysis**: Heatmap visualization across provinces and years
- ✅ **Distribution Analysis**: Statistical spread and outlier detection

### Advanced Features
- 🔬 **K-Means Clustering**: Group provinces by consumption profiles
- 📊 **ARIMA Forecasting**: Simple time series prediction
- 🌐 **Interactive Dashboard**: Streamlit web app with real-time filtering
- 🧪 **Unit Testing**: Automated validation (7 tests)
- 📱 **CLI Interface**: Command-line pipeline execution
- 📸 **Visual Documentation**: Screenshots and comprehensive README

## 📊 Data Schema

| Column | Type | Description |
|--------|------|-------------|
| `nama_provinsi` | string | Province name |
| `tahun` | int | Year (2018-2024) |
| `konsumsi_energi_kkal_per_kap_per_hari` | int | Energy consumption (kcal/capita/day) |
| `kode_provinsi` | int | Province code (optional) |

## 🔍 Key Insights

1. **Stability**: National average remained relatively stable with minor fluctuations
2. **Regional Disparity**: >800 kcal gap between highest and lowest consuming provinces
3. **Growth Leader**: Kalimantan Utara showed largest increase (+216 kcal, 2018→2024)
4. **Clustering**: Provinces group into 4 distinct consumption profiles

## 🧪 Testing

```bash
pytest tests/ -v
```

All 7 tests passing ✅

## 📝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`) 
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Data Source**: [data.go.id](https://data.go.id) - Indonesian Government Open Data
- **Libraries**: pandas, matplotlib, seaborn, scikit-learn, statsmodels, streamlit
- **Methodology**: Based on exploratory data analysis best practices

## 📞 Contact

**Author**: Memyer  
**Email**: mayeromega123@gmail.com  
**GitHub**: [@Memyer](https://github.com/Memyer)  

---

⭐ **Star this repo if you found it helpful!** ⭐
