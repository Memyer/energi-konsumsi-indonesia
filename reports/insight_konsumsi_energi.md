# Insight Konsumsi Energi per Kapita (2018–2024)

## Ringkasan Eksekutif
Analisis data konsumsi energi per kapita menunjukkan variasi antar provinsi yang signifikan selama periode 2018–2024. Rata-rata nasional mengalami peningkatan moderat sebesar 1.13% dari periode awal hingga akhir. Sumatera Selatan mencatat konsumsi tertinggi di 2024 (2530 kkal/kap/hari), sementara Sulawesi Barat terendah (1689 kkal/kap/hari), mengindikasikan gap struktural yang substansial antar wilayah.

## Temuan Utama
1. **Tren Nasional**: Konsumsi energi nasional naik 1.13% dari 2018 ke 2024, dengan rata-rata berkisar 2010-2044 kkal/kap/hari.
2. **Ranking 2024**: Sumatera Selatan memimpin konsumsi tertinggi; variasi regional mencerminkan perbedaan infrastruktur dan akses energi.
3. **Perubahan Terbesar**: Kalimantan Utara mencatat peningkatan terbesar (+216 kkal) dari 2018 ke 2024.
4. **Distribusi**: Terdapat heterogenitas yang konsisten antar provinsi dengan rentang lebih dari 800 kkal antara tertinggi dan terendah.

## Visualisasi Utama
- `figures/trend_nasional.png`: Tren rata-rata nasional 2018–2024 menunjukkan stabilitas dengan kenaikan ringan.
- `figures/top_10_provinsi_2024.png`: Ranking 10 provinsi tertinggi konsumsi energi 2024.
- `figures/bottom_10_provinsi_2024.png`: 10 provinsi dengan konsumsi terendah.
- `figures/heatmap_provinsi_tahun.png`: Pola spasial-temporal konsumsi seluruh provinsi.
- `figures/distribusi_tahunan.png`: Variabilitas konsumsi per tahun (boxplot).

## (Opsional) Clustering & Forecast
K-Means clustering mengelompokkan provinsi berdasarkan profil konsumsi 2018–2024. Model ARIMA sederhana memproyeksikan konsumsi nasional 2025, meskipun dengan keterbatasan pada indeks time series.

## Metodologi & Keterbatasan
- Tidak menyesuaikan perbedaan struktur umur atau tingkat urbanisasi.
- Data per kapita tidak menangkap variasi intra-provinsi.
- Potensi missing pada kode_provinsi tidak memengaruhi agregasi jika nama unik.
- Forecast sederhana; belum diuji stasioneritas mendalam.

## Rekomendasi Lanjutan
Integrasikan data: PDRB per kapita, tingkat kemiskinan, elektrifikasi, harga energi, dan intensitas industri untuk menjelaskan variasi. Evaluasi model yang lebih robust (Prophet / SARIMAX) dan peta choropleth untuk konteks spasial.
