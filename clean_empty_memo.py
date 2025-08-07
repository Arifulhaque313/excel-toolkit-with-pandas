import pandas as pd
import os

base_path = os.path.join(os.path.dirname(__file__), 'doc')

files_to_clean = ['official.xlsx', 'official_with_phones_filtered.xlsx']

for filename in files_to_clean:
    file_path = os.path.join(base_path, filename)
    df = pd.read_excel(file_path)

    if 'Memo' in df.columns:
        # Strip whitespace (if any)
        df['Memo'] = df['Memo'].astype(str).str.strip()

        # Drop rows where Memo is empty string or NaN
        df = df[~df['Memo'].isin(['', 'nan', 'NaN']) & (~df['Memo'].isna())]

    else:
        print(f"Warning: 'Memo' column not found in {filename}")

    cleaned_path = os.path.join(base_path, filename.replace('.xlsx', '_cleaned.xlsx'))
    df.to_excel(cleaned_path, index=False)
    print(f"✅ Cleaned file saved as: {cleaned_path}")
