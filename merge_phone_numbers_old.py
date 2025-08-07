import pandas as pd


official_df = pd.read_excel('/doc/official.xlsx')  
data_df = pd.read_excel('/doc/data_with_phones.xlsx')  

match_columns = ['Type', 'Date', 'Num', 'Name','Memo', 'Item', 'Account', 'Amount']  

merged_df = pd.merge(official_df, data_df[match_columns + ['Phone']], on=match_columns, how='left')
merged_df.to_excel('/doc/official_with_phones.xlsx', index=False)

print("✅ Phone numbers added and saved as 'official_with_phones.xlsx'")