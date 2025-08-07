import pandas as pd
import os

# Get the directory of the current script
base_path = os.path.join(os.path.dirname(__file__), 'doc')

# Load Excel files using relative path to 'doc' folder
official_df = pd.read_excel(os.path.join(base_path, 'official.xlsx'))
data_df = pd.read_excel(os.path.join(base_path, 'data_with_phones.xlsx'))

# Columns to match on
match_columns = ['Type', 'Date', 'Num', 'Name', 'Memo', 'Item', 'Account', 'Amount']  # Update if needed
phone_column = 'Phone'  # Update if phone column name differs

# Reduce second file to only needed columns and remove duplicates
data_trimmed = data_df[match_columns + [phone_column]].drop_duplicates()

# Merge to add phone numbers, keep all rows and order from official_df
merged_df = official_df.merge(data_trimmed, on=match_columns, how='left')

# Save output in the same 'doc' folder
output_file = os.path.join(base_path, 'official_with_phones.xlsx')
merged_df.to_excel(output_file, index=False)

print(f"✅ Done! Phone numbers added and saved as: {output_file}")
