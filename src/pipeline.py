"""Pipeline analisis konsumsi energi per kapita Indonesia 2018–2024.

Fungsi utama:
- load_data
- clean_columns
- cast_types
- national_trend
- rank_provinces
- heatmap_matrix
- plot_* (tren nasional, ranking, heatmap, distribusi)
- optional: clustering_kmeans, forecast_national

Dapat dipanggil sebagai modul CLI:
python -m src.pipeline --data data/energi_kalori_provinsi.csv --year 2024 --export figures/
"""
from __future__ import annotations
import argparse
import os
from pathlib import Path
from typing import List, Optional, Tuple
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from statsmodels.tsa.arima.model import ARIMA

REQUIRED_YEARS = list(range(2018, 2025))

# ---------------------- Data Loading & Cleaning ---------------------- #

def load_data(path: str | os.PathLike) -> pd.DataFrame:
    """Load CSV data.

    Parameters
    ----------
    path : str | Path
        Lokasi file CSV mentah.
    """
    df = pd.read_csv(path)
    return df


def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalisasi nama kolom jadi snake_case & trim whitespace."""
    mapping = {}
    new_cols = []
    for c in df.columns:
        c_trim = c.strip()
        c_norm = (
            c_trim.lower()
            .replace(" ", "_")
            .replace("-", "_")
            .replace("/", "_")
            .replace("(", "")
            .replace(")", "")
        )
        c_norm = "".join(ch for ch in c_norm if ch.isalnum() or ch == "_")
        new_cols.append(c_norm)
        mapping[c] = c_norm
    df = df.copy()
    df.columns = new_cols

    # Standarisasi nama yang kita perlukan
    rename_map_candidates = {
        'no': 'no',
        'kode_provinsi': 'kode_provinsi',
        'kode': 'kode_provinsi',
        'nama_provinsi': 'nama_provinsi',
        'provinsi': 'nama_provinsi',
        'tahun': 'tahun',
        'konsumsi_energi_kkal_per_kap_per_hari': 'konsumsi_energi_kkal_per_kap_per_hari',
        'konsumsi_energi_kkal_kap_hari': 'konsumsi_energi_kkal_per_kap_per_hari',
        'konsumsi_energi': 'konsumsi_energi_kkal_per_kap_per_hari',
        'konsumsi_energi_kkal': 'konsumsi_energi_kkal_per_kap_per_hari'
    }
    for col in list(df.columns):
        if col in rename_map_candidates:
            # target name
            target = rename_map_candidates[col]
            if col != target:
                df = df.rename(columns={col: target})
    return df


def cast_types(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if 'tahun' in df.columns:
        df['tahun'] = pd.to_numeric(df['tahun'], errors='coerce').astype('Int64')
    if 'konsumsi_energi_kkal_per_kap_per_hari' in df.columns:
        df['konsumsi_energi_kkal_per_kap_per_hari'] = pd.to_numeric(
            df['konsumsi_energi_kkal_per_kap_per_hari'], errors='coerce'
        ).astype('Int64')
    if 'kode_provinsi' in df.columns:
        df['kode_provinsi'] = pd.to_numeric(df['kode_provinsi'], errors='coerce').astype('Int64')
    return df


def validate_years(df: pd.DataFrame, years: List[int] = REQUIRED_YEARS) -> None:
    if 'tahun' not in df.columns:
        raise ValueError("Kolom 'tahun' tidak ditemukan")
    invalid = df.loc[~df['tahun'].isin(years), 'tahun'].unique()
    if len(invalid) > 0:
        raise ValueError(f"Terdapat tahun di luar rentang {years}: {invalid}")

# ---------------------- Feature / Aggregations ---------------------- #

def national_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Rata-rata nasional per tahun."""
    _req_cols(df, ['tahun', 'konsumsi_energi_kkal_per_kap_per_hari'])
    trend = (
        df.groupby('tahun', dropna=True)['konsumsi_energi_kkal_per_kap_per_hari']
        .mean()
        .reset_index(name='konsumsi_rata2_nasional')
        .sort_values('tahun')
    )
    # Tambahkan alias kolom sesuai spesifikasi (avg_nasional)
    trend['avg_nasional'] = trend['konsumsi_rata2_nasional']
    return trend


def rank_provinces(df: pd.DataFrame, year: int) -> pd.DataFrame:
    _req_cols(df, ['tahun', 'nama_provinsi', 'konsumsi_energi_kkal_per_kap_per_hari'])
    sub = df[df['tahun'] == year].copy()
    sub = sub.dropna(subset=['konsumsi_energi_kkal_per_kap_per_hari'])
    sub['rank'] = sub['konsumsi_energi_kkal_per_kap_per_hari'].rank(method='min', ascending=False).astype(int)
    sub = sub.sort_values('rank')
    return sub[['nama_provinsi', 'konsumsi_energi_kkal_per_kap_per_hari', 'rank']]


def heatmap_matrix(df: pd.DataFrame) -> pd.DataFrame:
    _req_cols(df, ['tahun', 'nama_provinsi', 'konsumsi_energi_kkal_per_kap_per_hari'])
    pivot = df.pivot_table(
        index='nama_provinsi', columns='tahun', values='konsumsi_energi_kkal_per_kap_per_hari', aggfunc='mean'
    )
    return pivot


def distribution_by_year(df: pd.DataFrame) -> pd.DataFrame:
    _req_cols(df, ['tahun', 'konsumsi_energi_kkal_per_kap_per_hari'])
    return df[['tahun', 'konsumsi_energi_kkal_per_kap_per_hari']].dropna()

# ---------------------- Plotting ---------------------- #

def _ensure_dir(path: str | os.PathLike):
    Path(path).mkdir(parents=True, exist_ok=True)


def plot_national_trend(trend: pd.DataFrame, outdir: str = 'figures') -> Path:
    _ensure_dir(outdir)
    plt.figure(figsize=(8,4))
    sns.lineplot(data=trend, x='tahun', y='konsumsi_rata2_nasional', marker='o')
    plt.title('Tren Rata-rata Nasional Konsumsi Energi per Kapita')
    plt.ylabel('Konsumsi (kkal/kap/hari)')
    plt.xlabel('Tahun')
    plt.tight_layout()
    path = Path(outdir)/'trend_nasional.png'
    plt.savefig(path, dpi=150)
    plt.close()
    return path


def plot_ranking(rank_df: pd.DataFrame, year: int, outdir: str = 'figures', top: int = 10) -> Tuple[Path, Path]:
    _ensure_dir(outdir)
    # Top
    top_df = rank_df.nsmallest(top, 'rank')
    plt.figure(figsize=(8,6))
    sns.barplot(data=top_df, x='konsumsi_energi_kkal_per_kap_per_hari', y='nama_provinsi')
    plt.title(f'Top {top} Provinsi Konsumsi Energi {year}')
    plt.xlabel('Konsumsi (kkal/kap/hari)')
    plt.ylabel('Provinsi')
    plt.tight_layout()
    ptop = Path(outdir)/f'top_{top}_provinsi_{year}.png'
    plt.savefig(ptop, dpi=150)
    plt.close()

    # Bottom
    bottom_df = rank_df.nlargest(top, 'rank').sort_values('rank', ascending=True)
    plt.figure(figsize=(8,6))
    sns.barplot(data=bottom_df, x='konsumsi_energi_kkal_per_kap_per_hari', y='nama_provinsi')
    plt.title(f'Bottom {top} Provinsi Konsumsi Energi {year}')
    plt.xlabel('Konsumsi (kkal/kap/hari)')
    plt.ylabel('Provinsi')
    plt.tight_layout()
    pbot = Path(outdir)/f'bottom_{top}_provinsi_{year}.png'
    plt.savefig(pbot, dpi=150)
    plt.close()
    return ptop, pbot


def plot_heatmap(pivot: pd.DataFrame, outdir: str = 'figures') -> Path:
    _ensure_dir(outdir)
    plt.figure(figsize=(10,10))
    sns.heatmap(pivot, cmap='viridis', annot=False)
    plt.title('Heatmap Konsumsi Energi per Kapita (Provinsi x Tahun)')
    plt.xlabel('Tahun')
    plt.ylabel('Provinsi')
    plt.tight_layout()
    path = Path(outdir)/'heatmap_provinsi_tahun.png'
    plt.savefig(path, dpi=150)
    plt.close()
    return path


def plot_distribution(dist_df: pd.DataFrame, outdir: str = 'figures') -> Path:
    _ensure_dir(outdir)
    plt.figure(figsize=(8,5))
    sns.boxplot(data=dist_df, x='tahun', y='konsumsi_energi_kkal_per_kap_per_hari')
    plt.title('Distribusi Konsumsi Energi per Kapita per Tahun')
    plt.xlabel('Tahun')
    plt.ylabel('Konsumsi (kkal/kap/hari)')
    plt.tight_layout()
    path = Path(outdir)/'distribusi_tahunan.png'
    plt.savefig(path, dpi=150)
    plt.close()
    return path

# ---------------------- Optional Features ---------------------- #

def clustering_kmeans(df: pd.DataFrame, n_clusters: int = 4, random_state: int = 42) -> pd.DataFrame:
    pivot = heatmap_matrix(df)
    # centering per tahun
    pivot_centered = pivot.subtract(pivot.mean(axis=0), axis=1).fillna(0)
    km = KMeans(n_clusters=n_clusters, random_state=random_state, n_init='auto')
    labels = km.fit_predict(pivot_centered)
    out = pivot_centered.copy()
    out['cluster'] = labels
    return out


def forecast_national(trend: pd.DataFrame, steps: int = 1) -> pd.DataFrame:
    series = trend.set_index('tahun')['konsumsi_rata2_nasional'].astype(float)
    # simple ARIMA(1,1,1) fallback try-catch
    order = (1,1,1)
    try:
        model = ARIMA(series, order=order)
        res = model.fit()
        fc = res.get_forecast(steps=steps)
        frame = fc.summary_frame()
        frame['forecast_year'] = np.arange(series.index.max()+1, series.index.max()+1+steps)
        frame = frame.rename(columns={'mean':'forecast','mean_ci_lower':'lower','mean_ci_upper':'upper'})
        return frame[['forecast_year','forecast','lower','upper']]
    except Exception as e:  # pragma: no cover - fallback
        future_year = series.index.max()+1
        last = series.iloc[-1]
        return pd.DataFrame({
            'forecast_year':[future_year],
            'forecast':[last],
            'lower':[last],
            'upper':[last]
        })

# ---------------------- Utilities ---------------------- #

def _req_cols(df: pd.DataFrame, cols: List[str]):
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

# ---------------------- CLI ---------------------- #

def run_pipeline(data_path: str, export_dir: str, year: int = 2024, do_cluster: bool = True, do_forecast: bool = True):
    df = load_data(data_path)
    df = clean_columns(df)
    df = cast_types(df)
    validate_years(df)

    # Save clean parquet
    clean_path = Path('data')/ 'energi_kalori_provinsi_clean.parquet'
    clean_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(clean_path, index=False)

    trend = national_trend(df)
    rank_df = rank_provinces(df, year)
    pivot = heatmap_matrix(df)
    dist_df = distribution_by_year(df)

    plot_national_trend(trend, export_dir)
    plot_ranking(rank_df, year, export_dir)
    plot_heatmap(pivot, export_dir)
    plot_distribution(dist_df, export_dir)

    if do_cluster:
        cluster_df = clustering_kmeans(df)
        cluster_df.to_csv(Path(export_dir)/'clusters.csv')
        # Simple bar count plot
        plt.figure(figsize=(5,3))
        cluster_df['cluster'].value_counts().sort_index().plot(kind='bar')
        plt.title('Jumlah Provinsi per Cluster')
        plt.xlabel('Cluster')
        plt.ylabel('Count')
        plt.tight_layout()
        plt.savefig(Path(export_dir)/'cluster_counts.png', dpi=150)
        plt.close()
    if do_forecast:
        fc = forecast_national(trend, steps=1)
        fc.to_csv(Path(export_dir)/'forecast_2025.csv', index=False)
        # Plot forecast
        plt.figure(figsize=(6,4))
        plt.plot(trend['tahun'], trend['konsumsi_rata2_nasional'], marker='o', label='Historis')
        fy = fc['forecast_year']
        plt.plot(fy, fc['forecast'], marker='x', color='red', label='Forecast')
        plt.fill_between(fy, fc['lower'], fc['upper'], color='red', alpha=0.2, label='CI')
        plt.xlabel('Tahun')
        plt.ylabel('Konsumsi (kkal/kap/hari)')
        plt.title('Forecast Rata-rata Nasional 2025')
        plt.legend()
        plt.tight_layout()
        plt.savefig(Path(export_dir)/'forecast_2025.png', dpi=150)
        plt.close()

    return {
        'clean_data': clean_path,
        'trend': trend,
        'ranking': rank_df,
        'pivot': pivot,
        'distribution': dist_df
    }


def main():
    parser = argparse.ArgumentParser(description='Pipeline Analisis Konsumsi Energi')
    parser.add_argument('--data', required=True, help='Path ke CSV input')
    parser.add_argument('--export', default='figures', help='Direktori output grafik')
    parser.add_argument('--year', type=int, default=2024, help='Tahun ranking')
    parser.add_argument('--no-cluster', action='store_true', help='Nonaktifkan clustering')
    parser.add_argument('--no-forecast', action='store_true', help='Nonaktifkan forecast')
    args = parser.parse_args()

    run_pipeline(
        data_path=args.data,
        export_dir=args.export,
        year=args.year,
        do_cluster=not args.no_cluster,
        do_forecast=not args.no_forecast
    )

if __name__ == '__main__':  # pragma: no cover
    main()
