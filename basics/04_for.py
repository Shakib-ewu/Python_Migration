# FOR = repeat code once for each item

# 1. Loop over a list
skus = ["TS-001", "TS-002", "TS-003"]
for sku in skus:
    print("Checking", sku)

# 2. Loop over numbers. range(1, 6) gives 1,2,3,4,5 (6 is NOT included)
for number in range(1, 6):
    print(number)

# 3. for + if: print only numbers divisible by 3
#    % gives the remainder. 9 % 3 is 0, 10 % 3 is 1
for number in range(1, 16):
    if number % 3 == 0:
        print(number, "is divisible by 3")

# 4. Count things
quantities = [5, 0, 12, 0, 3]
out_of_stock = 0
for qty in quantities:
    if qty == 0:
        out_of_stock = out_of_stock + 1
print("Out of stock:", out_of_stock)

# 5. Collect things into a new list
products = [
    {"sku": "TS-001", "barcode": "111"},
    {"sku": "TS-002", "barcode": ""},
    {"sku": "TS-003", "barcode": "333"},
]
missing = []
for product in products:
    if not product["barcode"]:
        missing.append(product["sku"])
print("Missing barcode:", missing)

# 6. All together: compare old system with new store
old_stock = {"TS-001": 5, "TS-002": 8, "TS-003": 2}
new_stock = {"TS-001": 5, "TS-002": 6}

for sku, old_qty in old_stock.items():
    if sku not in new_stock:
        print(sku, "FAIL: not found in new store")
    elif new_stock[sku] != old_qty:
        print(sku, "FAIL: expected", old_qty, "got", new_stock[sku])
    else:
        print(sku, "PASS")
