# TUPLE = like a list, but it cannot be changed. Written with ( )

# 1. Create and read
size = ("S", "M", "L")
print(size[0], size[-1], len(size))     # -1 means the last item

# 2. Changing a tuple raises TypeError
try:
    size[0] = "XL"
except TypeError:
    print("A tuple cannot be changed")

# 3. Unpacking: one line puts each value in its own variable
row = ("TS-001", "Red Hoodie", 25)
sku, title, price = row
print(sku, "|", title, "|", price)


# 4. A function can return several values as a tuple
def count_results(results):
    passed = results.count("PASS")
    return passed, len(results) - passed


passed, failed = count_results(["PASS", "FAIL", "PASS"])
print("Passed:", passed, "Failed:", failed)

# 5. A tuple can be a dict key. Here the key is (SKU, location)
old_stock = {("TS-001", "Shop"): 5, ("TS-001", "Warehouse"): 20}
new_stock = {("TS-001", "Shop"): 5, ("TS-001", "Warehouse"): 18}

for (sku, location), qty in old_stock.items():
    found = new_stock.get((sku, location))
    print(sku, location, "PASS" if found == qty else "FAIL")

# 6. zip joins two lists into pairs. strict=True fails if lengths differ
skus = ["TS-001", "TS-002"]
quantities = [5, 8]
for sku, qty in zip(skus, quantities, strict=True):
    print(sku, qty)

# 7. enumerate gives a row number with each item
for number, sku in enumerate(skus, start=1):
    print(number, sku)
