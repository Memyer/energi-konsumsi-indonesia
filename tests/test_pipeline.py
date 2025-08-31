import pandas as pd
from src import pipeline

# Create a small synthetic dataset for tests
DATA = pd.DataFrame({
    'no': [1,2,3,4],
    'kode_provinsi': [11, 12, 13, 14],
    'nama_provinsi': ['Aceh', 'Sumatera Utara', 'Sumatera Barat', 'Riau'],
    'tahun': [2019, 2019, 2019, 2019],  # uniform year for ranking test
    'konsumsi_energi_kkal_per_kap_per_hari': [2100, 2000, 1900, 1950]
})

def test_clean_columns_idempotent():
    df = pipeline.clean_columns(DATA)
    assert 'nama_provinsi' in df.columns


def test_cast_types_year_range():
    df = pipeline.cast_types(DATA)
    # Validate year type
    assert str(df['tahun'].dtype).startswith('Int')


def test_national_trend():
    trend = pipeline.national_trend(DATA)
    assert 'konsumsi_rata2_nasional' in trend.columns


def test_rank_provinces():
    rank = pipeline.rank_provinces(DATA, 2019)
    assert len(rank) == 4
    assert 'rank' in rank.columns


def test_heatmap_matrix():
    pivot = pipeline.heatmap_matrix(DATA)
    assert 2019 in pivot.columns
    assert 'Aceh' in pivot.index


def test_distribution_by_year():
    dist = pipeline.distribution_by_year(DATA)
    assert set(dist.columns) == {'tahun', 'konsumsi_energi_kkal_per_kap_per_hari'}


def test_validate_years_error():
    bad = DATA.copy()
    bad.loc[0, 'tahun'] = 2030
    try:
        pipeline.validate_years(bad)
        assert False, 'Should have raised ValueError for invalid year'
    except ValueError:
        assert True
