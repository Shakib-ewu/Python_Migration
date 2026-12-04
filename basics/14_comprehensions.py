# COMPREHENSION = a short way to build a list, dict or set with a loop

products = [
    {"sku": "TS-001", "vendor": "Acme", "barcode": "111", "qty": 5},
    {"sku": "TS-002", "vendor": "Bolt", "barcode": "", "qty": 0},
    {"sku": "TS-003", "vendor": "Acme", "barcode": "333", "qty": 12},
]

# 1. The long way
skus = []
for product in products:
    skus.append(product["sku"])
print(skus)

# 2. The same thing in one line
skus = [product["sku"] for product in products]
print(skus)

# 3. Add "if" to keep only some items
missing = [p["sku"] for p in products if not p["barcode"]]
print("Missing barcode:", missing)

# 4. Dict comprehension: find a qty quickly by SKU
qty_by_sku = {p["sku"]: p["qty"] for p in products}
print(qty_by_sku)
print("TS-003 has", qty_by_sku["TS-003"])

# 5. Set comprehension: unique values only
vendors = {p["vendor"] for p in products}
print("Vendors:", sorted(vendors))

# 6. sum, any and all work with the same idea
print("Total qty:", sum(p["qty"] for p in products))
print("Any out of stock:", any(p["qty"] == 0 for p in products))
print("All have a barcode:", all(p["barcode"] for p in products))
