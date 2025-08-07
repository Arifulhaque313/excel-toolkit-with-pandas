import pandas as pd
import os
import numpy as np

base_path = os.path.join(os.path.dirname(__file__), 'doc')

official_file = os.path.join(base_path, 'official_cleaned.xlsx')
merged_file = os.path.join(base_path, 'official_with_phones_filtered_cleaned.xlsx')
output_file = os.path.join(base_path, 'final_filtered.xlsx')

def normalize_df(df):
    # Strip column names
    df.columns = df.columns.str.strip()

    for col in df.columns:
        if df[col].dtype == 'object':
            # Strip strings and replace empty strings with NaN
            df[col] = df[col].astype(str).str.strip()
            df[col].replace(['', 'nan', 'NaN'], np.nan, inplace=True)
        elif pd.api.types.is_datetime64_any_dtype(df[col]):
            # Convert datetime to string uniformly
            df[col] = df[col].dt.strftime('%Y-%m-%d %H:%M:%S')
    return df

# Load data
official_df = pd.read_excel(official_file)
merged_df = pd.read_excel(merged_file)

# Normalize both dataframes
official_df = normalize_df(official_df)
merged_df = normalize_df(merged_df)

# Align columns: keep only columns present in official_df and reorder merged_df to same order
common_cols = [col for col in official_df.columns if col in merged_df.columns]
merged_df = merged_df[common_cols]
official_df = official_df[common_cols]

# Create composite keys for full row comparison
def create_key(df):
    return df.fillna('').astype(str).agg('||'.join, axis=1)

official_keys = set(create_key(official_df))
merged_keys = create_key(merged_df)

# Filter merged_df to keep rows fully matching official_df
mask = merged_keys.isin(official_keys)
filtered_df = merged_df[mask].copy()

filtered_df.to_excel(output_file, index=False)
print(f"✅ Done! Filtered rows saved to: {output_file}")
print(f"Rows before filtering: {len(merged_df)}, after filtering: {len(filtered_df)}")
