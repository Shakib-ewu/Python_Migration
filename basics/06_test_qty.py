# Tests for the "quantity above 0" filter. Prints PASS or FAIL.

from pathlib import Path
import pandas as pd

FILE = Path(__file__).parent.parent / "Copy of Products Nov 13.xlsx"

df = pd.read_excel(FILE, dtype=str)
df.columns = df.columns.str.strip()
qty = pd.to_numeric(df["On Hand Qty"], errors="coerce")

# The filter being tested
in_stock = df[qty > 0]
left_out = df[~(qty > 0)]          # ~ means "not": all the other rows


# A function, so we don't repeat the same if/else
def check(name, ok):
    if ok:
        print("PASS:", name)
    else:
        print("FAIL:", name)


check("every qty is a number", qty.notna().all())
check("every kept row is above 0", (pd.to_numeric(in_stock["On Hand Qty"]) > 0).all())
check("no left-out row is above 0", not (pd.to_numeric(left_out["On Hand Qty"]) > 0).any())
check("kept + left out = total", len(in_stock) + len(left_out) == len(df))

print("Kept:", len(in_stock), "| Left out:", len(left_out), "| Total:", len(df))
