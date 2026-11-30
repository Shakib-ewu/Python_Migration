# DICT = pairs of key: value, inside { }
# You find a value by its name (key), not by its position.

product = {
    "title": "Blue T-Shirt",
    "sku": "TS-001",
    "price": 25,
    "qty": 8,
}

# 1. Read a value
print(product["title"])
print(product["price"])

# 2. Safe read: no crash if the key is missing
print(product.get("barcode"))               # None
print(product.get("barcode", "missing"))    # your own default

# 3. Add and change
product["barcode"] = "8901234567890"   # new key
product["qty"] = 5                     # existing key
print(product)

# 4. Does a key exist?
print("sku" in product)

# 5. Go through every pair
for key, value in product.items():
    print(key, "->", value)

# 6. List of dicts: like rows in a spreadsheet
products = [
    {"sku": "TS-001", "qty": 5},
    {"sku": "TS-002", "qty": 0},
]
print(products[1]["sku"])    # second row, "sku" column
