import pandas as pd
import os

def clean_df(df, cols):
    # Strip column names whitespace
    df.columns = df.columns.str.strip()
    # For each matching column, strip strings and normalize types
    for col in cols:
        if col in df.columns:
            # Strip whitespace if string type
            if df[col].dtype == 'object':
                df[col] = df[col].str.strip()
            # Convert dates to string for uniformity (optional)
            if pd.api.types.is_datetime64_any_dtype(df[col]):
                df[col] = df[col].dt.strftime('%Y-%m-%d %H:%M:%S')
    return df

# Paths
base_path = os.path.join(os.path.dirname(__file__), 'doc')
official_path = os.path.join(base_path, 'official.xlsx')
merged_path = os.path.join(base_path, 'official_with_phones.xlsx')
filtered_output_path = os.path.join(base_path, 'official_with_phones_filtered.xlsx')

# Columns to match
match_columns = ['Type', 'Date', 'Num', 'Name', 'Memo', 'Item', 'Account', 'Amount']

# Load files
official_df = pd.read_excel(official_path)
merged_df = pd.read_excel(merged_path)

# Clean dataframes for robust matching
official_df = clean_df(official_df, match_columns)
merged_df = clean_df(merged_df, match_columns)

# Set indexes for filtering
official_index = official_df.set_index(match_columns).index
merged_index = merged_df.set_index(match_columns).index

# Filter merged_df to keep only rows present in official_df
mask = merged_index.isin(official_index)
filtered_df = merged_df.loc[mask].copy()

# Save filtered dataframe
filtered_df.to_excel(filtered_output_path, index=False)

print(f"✅ Filtering done! Saved filtered data to {filtered_output_path}")
