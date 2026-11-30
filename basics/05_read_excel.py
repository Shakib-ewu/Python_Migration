# pd.read_excel() loads an Excel sheet into a table called a DataFrame (df)

from pathlib import Path
import pandas as pd

# The Excel file is one folder above this script
FILE = Path(__file__).parent.parent / "Copy of Products Nov 13.xlsx"

# 1. Read the file. dtype=str keeps barcodes as text, not numbers
print("Reading... (a big file takes a few seconds)")
df = pd.read_excel(FILE, dtype=str)

# 2. How big is it?
print("Rows, columns:", df.shape)

# 3. Column names. strip() removes extra spaces, e.g. " On Hand Qty"
df.columns = df.columns.str.strip()
print(list(df.columns))

# 4. Look at the first 5 rows of a few columns
print(df[["Barcode", "Title", "Price", "On Hand Qty"]].head())

# 5. Text to numbers, so we can compare them
qty = pd.to_numeric(df["On Hand Qty"], errors="coerce")

# 6. Filter: keep only rows with stock
in_stock = df[qty > 0]
print("Rows with qty above 0:", len(in_stock))

# 7. QA checks
print("Missing barcode:", df["Barcode"].isna().sum())
print("Rows with a repeated barcode:", df["Barcode"].dropna().duplicated(keep=False).sum())
