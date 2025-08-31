import streamlit as st
import pandas as pd
from pathlib import Path
from src import pipeline

st.set_page_config(page_title="Dashboard Konsumsi Energi", layout="wide")

@st.cache_data
def load_clean_data(path: str):
    df = pipeline.load_data(path)
    df = pipeline.clean_columns(df)
    df = pipeline.cast_types(df)
    return df

DATA_PATH = 'data/energi_kalori_provinsi.csv'
if not Path(DATA_PATH).exists():
    st.warning('File data belum tersedia di data/energi_kalori_provinsi.csv')
else:
    df = load_clean_data(DATA_PATH)
    tahun_opsi = sorted(df['tahun'].dropna().unique())
    prov_opsi = sorted(df['nama_provinsi'].dropna().unique())

    with st.sidebar:
        tahun = st.selectbox('Pilih Tahun', tahun_opsi, index=len(tahun_opsi)-1)
        prov = st.selectbox('Pilih Provinsi', prov_opsi, index=0)

    # Metrics
    rank_df = pipeline.rank_provinces(df, tahun)
    prov_row = rank_df[rank_df['nama_provinsi'] == prov]
    nasional = pipeline.national_trend(df)
    nilai_nasional = float(nasional[nasional['tahun']==tahun]['konsumsi_rata2_nasional']) if tahun in nasional['tahun'].values else float('nan')

    col1, col2, col3 = st.columns(3)
    if not prov_row.empty:
        val = int(prov_row['konsumsi_energi_kkal_per_kap_per_hari'].iloc[0])
        rank = int(prov_row['rank'].iloc[0])
        col1.metric('Konsumsi Provinsi', f"{val:,} kkal")
        col2.metric('Rank Nasional', rank)
        col3.metric('Rata-rata Nasional', f"{nilai_nasional:,.0f} kkal")

    # Trend chart
    trend = nasional
    st.subheader('Tren Nasional')
    st.line_chart(trend.set_index('tahun')['konsumsi_rata2_nasional'])

    # Prov vs Nasional
    st.subheader(f'Tren {prov} vs Nasional')
    prov_trend = df[df['nama_provinsi']==prov].groupby('tahun')['konsumsi_energi_kkal_per_kap_per_hari'].mean()
    combo = pd.DataFrame({
        'Nasional': trend.set_index('tahun')['konsumsi_rata2_nasional'],
        prov: prov_trend
    })
    st.line_chart(combo)

    # Ranking table
    st.subheader(f'Ranking {tahun}')
    st.dataframe(rank_df[['rank','nama_provinsi','konsumsi_energi_kkal_per_kap_per_hari']].set_index('rank'))
