from pathlib import Path

readme_content = """
# Excel Data Cleaning & Filtering Scripts

This project includes Python scripts to clean, merge, and filter Excel files based on a consistent data structure.

---

## 📝 Required Columns

All Excel files must include the following columns **in this exact order**:

- `Type`
- `Date`
- `Num`
- `Name`
- `Memo`
- `Item`
- `Account`
- `Amount`

The `data_with_phones.xlsx` file should include all of the above columns **plus** one additional column:

- `Phone`

---

## 📁 Directory Structure

All Excel files must be placed inside a folder named:

doc/

makefile
Always show details

Copy

Example:

project-root/
│
├── clean_empty_memo.py
├── count_row.py
├── filter_merged_rows.py
├── merge_phone_numbers.py
└── doc/
├── official.xlsx
├── data_with_phones.xlsx
└── other_excel_files.xlsx

yaml
Always show details

Copy

---

## 🛠️ Scripts Overview

### 1. `clean_empty_memo.py`

- Removes rows with empty, null, or NaN values in the `Memo` column.
- Output: cleaned file saved in `doc/` with `_cleaned` suffix.

### 2. `count_row.py`

- Counts total rows in a specified Excel file.
- Prints the number of rows to the terminal.

### 3. `merge_phone_numbers.py`

- Merges phone numbers from `data_with_phones.xlsx` into `official.xlsx`.
- Only includes rows that match on all columns.
- Output: `official_with_phones.xlsx`

### 4. `filter_merged_rows.py`

- Compares `official_cleaned.xlsx` and `official_with_phones_filtered_cleaned.xlsx`
- Keeps only rows in the second file that exactly match a row in the first file (across all columns).
- Output: `final_filtered.xlsx`

---

## ▶️ How to Run

Make sure you have **Python 3** and required packages installed.

### Step 1: Install dependencies

```bash
pip3 install pandas openpyxl
Step 2: Run a script
Example:

bash
Always show details

Copy
python3 clean_empty_memo.py
python3 count_row.py
python3 merge_phone_numbers.py
python3 filter_merged_rows.py
✅ Notes
All Excel files should be .xlsx

Clean files will be saved in the same doc/ folder

Make sure column names are exact (case-sensitive)

"""

readme_path = Path("README.md")
readme_path.write_text(readme_content.strip())
readme_path

Always show details

Copy
Result
PosixPath('README.md')