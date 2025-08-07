import pandas as pd
import os

# Path to your 'doc' folder (relative to this script)
base_path = os.path.join(os.path.dirname(__file__), 'doc')

# List all Excel files in the folder
excel_files = [f for f in os.listdir(base_path) if f.endswith('.xlsx')]

for file in excel_files:
    file_path = os.path.join(base_path, file)
    df = pd.read_excel(file_path)
    print(f"File: {file} | Rows: {len(df)}")