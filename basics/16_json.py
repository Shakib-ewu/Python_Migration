# JSON = text format for data. Most store APIs send and receive JSON

import json
from pathlib import Path
from tempfile import TemporaryDirectory

# 1. JSON text -> Python. loads = "load string"
text = '{"title": "Red Hoodie", "active": true, "note": null, "variants": []}'
data = json.loads(text)
print(data)             # true becomes True, null becomes None

# 2. Data can be nested: a dict that holds a list of dicts
product = {
    "title": "Red Hoodie",
    "variants": [
        {"sku": "TS-001-S", "price": "25.00", "qty": 5},
        {"sku": "TS-001-M", "price": "25.00", "qty": 0},
        {"sku": "TS-001-L", "price": "27.00"},
    ],
}

# 3. Python -> JSON text. indent=2 makes it easy to read
print(json.dumps(product, indent=2))

# 4. Reach inside
print(product["variants"][0]["sku"])

# 5. .get() gives a default when a key is missing, so there is no error
for variant in product["variants"]:
    print(variant["sku"], variant.get("qty", "NO QTY"))

# 6. Write a JSON file and read it back
with TemporaryDirectory() as folder:
    file = Path(folder) / "product.json"
    file.write_text(json.dumps(product), encoding="utf-8")
    loaded = json.loads(file.read_text(encoding="utf-8"))

print("Same after saving:", loaded == product)

# 7. QA check: unlike CSV, JSON keeps types. "25.00" is text, 5 is a number
first = loaded["variants"][0]
print(type(first["price"]), type(first["qty"]))
