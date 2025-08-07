import os
import pandas as pd

# Path to the 'doc' folder
doc_folder = os.path.join(os.path.dirname(__file__), 'doc')

# List all Excel files in the 'doc' folder
excel_files = [f for f in os.listdir(doc_folder) if f.endswith('.xlsx')]

for file in excel_files:
    file_path = os.path.join(doc_folder, file)
    
    try:
        # Read the file
        df = pd.read_excel(file_path)
        
        # Keep only headers
        empty_df = df.iloc[0:0]
        
        # Save back the file with only headers
        empty_df.to_excel(file_path, index=False)
        
        print(f"✅ Emptied: {file}")
    except Exception as e:
        print(f"❌ Failed to process {file}: {e}")
