"""
Generate Sample CSVs from Raw MSHA Data Files

Creates clean, small CSV samples (200 rows) from each raw pipe-delimited
text file for easy viewing and presentation. Also filters coal-mine-only
samples where applicable.

Output: data/samples/*.csv
"""

import pandas as pd
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(PROJECT_ROOT, 'data', 'raw')
SAMPLES_DIR = os.path.join(PROJECT_ROOT, 'data', 'samples')
SAMPLE_ROWS = 200


def load_pipe_file(filename, nrows=None):
    """Load a pipe-delimited MSHA text file."""
    filepath = os.path.join(RAW_DIR, filename)
    if not os.path.exists(filepath):
        print(f"  ⚠ File not found: {filename}")
        return None
    df = pd.read_csv(
        filepath, sep='|', encoding='latin-1',
        low_memory=False, nrows=nrows, on_bad_lines='warn'
    )
    # Clean string columns
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip().str.strip('"')
    return df


def main():
    os.makedirs(SAMPLES_DIR, exist_ok=True)
    print("=" * 60)
    print("GENERATING DATA SAMPLES")
    print("=" * 60)

    # ── 1. Accidents ──
    print("\n[1/8] Accidents.txt ...")
    df = load_pipe_file('Accidents.txt', nrows=5000)
    if df is not None:
        # Full sample
        df.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'accidents_sample.csv'), index=False
        )
        # Coal-only sample
        coal = df[df['COAL_METAL_IND'] == 'C']
        coal.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'accidents_coal_sample.csv'), index=False
        )
        print(f"  ✅ accidents_sample.csv ({SAMPLE_ROWS} rows)")
        print(f"  ✅ accidents_coal_sample.csv ({min(len(coal), SAMPLE_ROWS)} rows)")

    # ── 2. Mines ──
    print("\n[2/8] Mines.txt ...")
    df = load_pipe_file('Mines.txt', nrows=5000)
    if df is not None:
        df.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'mines_sample.csv'), index=False
        )
        coal = df[df['COAL_METAL_IND'].isin(['C', 'Coal'])]
        coal.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'mines_coal_sample.csv'), index=False
        )
        print(f"  ✅ mines_sample.csv ({SAMPLE_ROWS} rows)")
        print(f"  ✅ mines_coal_sample.csv ({min(len(coal), SAMPLE_ROWS)} rows)")

    # ── 3. Production ──
    print("\n[3/8] MinesProdYearly.txt ...")
    df = load_pipe_file('MinesProdYearly.txt', nrows=5000)
    if df is not None:
        df.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'production_sample.csv'), index=False
        )
        coal = df[df['C_M_IND'] == 'C'] if 'C_M_IND' in df.columns else df
        coal.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'production_coal_sample.csv'), index=False
        )
        print(f"  ✅ production_sample.csv ({SAMPLE_ROWS} rows)")
        print(f"  ✅ production_coal_sample.csv ({min(len(coal), SAMPLE_ROWS)} rows)")

    # ── 4. Inspections ──
    print("\n[4/8] Inspections.txt ...")
    df = load_pipe_file('Inspections.txt', nrows=5000)
    if df is not None:
        df.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'inspections_sample.csv'), index=False
        )
        coal = df[df['COAL_METAL_IND'].isin(['C', 'Coal'])] if 'COAL_METAL_IND' in df.columns else df
        coal.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'inspections_coal_sample.csv'), index=False
        )
        print(f"  ✅ inspections_sample.csv ({SAMPLE_ROWS} rows)")
        print(f"  ✅ inspections_coal_sample.csv ({min(len(coal), SAMPLE_ROWS)} rows)")

    # ── 5. Violations ──
    print("\n[5/8] Violations.txt ...")
    df = load_pipe_file('Violations.txt', nrows=5000)
    if df is not None:
        df.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'violations_sample.csv'), index=False
        )
        coal = df[df['COAL_METAL_IND'] == 'C'] if 'COAL_METAL_IND' in df.columns else df
        coal.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'violations_coal_sample.csv'), index=False
        )
        print(f"  ✅ violations_sample.csv ({SAMPLE_ROWS} rows)")
        print(f"  ✅ violations_coal_sample.csv ({min(len(coal), SAMPLE_ROWS)} rows)")

    # ── 6. Area Samples ──
    print("\n[6/8] AreaSamples.txt ...")
    df = load_pipe_file('AreaSamples.txt')
    if df is not None:
        df.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'area_samples_sample.csv'), index=False
        )
        print(f"  ✅ area_samples_sample.csv ({min(len(df), SAMPLE_ROWS)} rows)")

    # ── 7. Coal Dust Samples ──
    print("\n[7/8] CoalDustSamples.txt ...")
    df = load_pipe_file('CoalDustSamples.txt', nrows=5000)
    if df is not None:
        df.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'coal_dust_samples_sample.csv'), index=False
        )
        print(f"  ✅ coal_dust_samples_sample.csv ({SAMPLE_ROWS} rows)")

    # ── 8. 107(a) Orders Issued ──
    print("\n[8/8] 107(a)OrdersIssued.csv ...")
    filepath = os.path.join(RAW_DIR, '107(a)OrdersIssued.csv')
    if os.path.exists(filepath):
        # This file has a special header; skip the first 2 rows
        df = pd.read_csv(filepath, sep='|', encoding='latin-1',
                         skiprows=2, low_memory=False, on_bad_lines='warn')
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].str.strip().str.strip('"')
        df.head(SAMPLE_ROWS).to_csv(
            os.path.join(SAMPLES_DIR, 'orders_issued_sample.csv'), index=False
        )
        print(f"  ✅ orders_issued_sample.csv ({min(len(df), SAMPLE_ROWS)} rows)")

    # ── 9. Weather Grid Cache (already CSV) ──
    print("\n[bonus] weather_grid_cache.csv ...")
    weather_path = os.path.join(PROJECT_ROOT, 'data', 'processed', 'weather_grid_cache.csv')
    if os.path.exists(weather_path):
        df = pd.read_csv(weather_path)
        df.to_csv(os.path.join(SAMPLES_DIR, 'weather_data.csv'), index=False)
        print(f"  ✅ weather_data.csv ({len(df)} rows — full file, small enough)")

    print("\n" + "=" * 60)
    print(f"✅ ALL SAMPLES SAVED TO: data/samples/")
    print("=" * 60)


if __name__ == '__main__':
    main()
