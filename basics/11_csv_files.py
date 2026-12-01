# CSV = a plain text table: one row per line, commas between values

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

products = [
    {"sku": "TS-001", "barcode": "000111", "qty": 5},
    {"sku": "TS-002", "barcode": "000222", "qty": 0},
    {"sku": "TS-003", "barcode": "", "qty": 3},
]

# A temporary folder is deleted automatically, so your project stays clean
with TemporaryDirectory() as folder:
    file = Path(folder) / "products.csv"

    # 1. Write. "with" closes the file for you
    with open(file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["sku", "barcode", "qty"])
        writer.writeheader()
        writer.writerows(products)

    # 2. Read. Each row becomes a dict
    with open(file, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

# 3. Every value read from a CSV is text
print(rows[0])
print(type(rows[0]["qty"]))

# 4. So convert before you do maths
total = 0
for row in rows:
    total = total + int(row["qty"])
print("Total qty:", total)

# 5. QA checks
print("Row count matches:", len(rows) == len(products))
for row in rows:
    if not row["barcode"]:
        print("Missing barcode:", row["sku"])
