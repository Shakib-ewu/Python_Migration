# PANDAS: compare two tables. No Excel file needed, the data is typed here

import pandas as pd

# "Int64" (capital I) keeps whole numbers whole, even when a value is missing
old = pd.DataFrame(
    {"sku": ["TS-001", "TS-002", "TS-003"], "qty": [5, 8, 2]}
).astype({"qty": "Int64"})
new = pd.DataFrame(
    {"sku": ["TS-001", "TS-002", "TS-009"], "qty": [5, 6, 1]}
).astype({"qty": "Int64"})

# 1. merge joins the tables by SKU
#    how="outer" keeps every SKU from both sides
#    indicator=True adds a _merge column that says where each row came from
both = old.merge(new, on="sku", how="outer", suffixes=("_old", "_new"), indicator=True)
print(both)

# 2. Only in the old system
missing = both[both["_merge"] == "left_only"]
print("Missing in new:", missing["sku"].tolist())

# 3. Only in the new system
extra = both[both["_merge"] == "right_only"]
print("Extra in new:", extra["sku"].tolist())

# 4. In both systems, but the qty is different
matched = both[both["_merge"] == "both"]
different = matched[matched["qty_old"] != matched["qty_new"]]
print("Different qty:")
print(different[["sku", "qty_old", "qty_new"]].to_string(index=False))

# 5. groupby: total stock for each location
stock = pd.DataFrame(
    {
        "location": ["Shop", "Warehouse", "Shop", "Warehouse"],
        "qty": [5, 20, 3, 7],
    }
)
print(stock.groupby("location")["qty"].sum())
