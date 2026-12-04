# ALL TOGETHER: compare the old system with the new store and print a report

from decimal import Decimal

old_products = [
    {"sku": "TS-001", "title": "Red Hoodie", "price": "25", "qty": "5"},
    {"sku": "TS-002", "title": "Blue Cap", "price": "10.50", "qty": "8"},
    {"sku": "TS-003", "title": "Green Bag", "price": "40.00", "qty": "2"},
    {"sku": "TS-004", "title": "Black Socks", "price": "5.00", "qty": "20"},
]
new_products = [
    {"sku": "TS-001", "title": "Red Hoodie ", "price": "25.00", "qty": "5"},
    {"sku": "TS-002", "title": "Blue Cap", "price": "10.05", "qty": "8"},
    {"sku": "TS-004", "title": "BLACK SOCKS", "price": "5.00", "qty": "18"},
    {"sku": "TS-009", "title": "Test Item", "price": "1.00", "qty": "1"},
]


# 1. Clean values first, so only real differences fail.
#    Here we decide that extra spaces and CAPITALS do not matter
def clean(product):
    return {
        "title": product["title"].strip().lower(),
        "price": Decimal(product["price"]),     # exact, good for money
        "qty": int(product["qty"]),
    }


# 2. Make a lookup by SKU
old = {p["sku"]: clean(p) for p in old_products}
new = {p["sku"]: clean(p) for p in new_products}


# 3. Return the names of the fields that are different
def differences(before, after):
    return [field for field in before if before[field] != after[field]]


# 4. Check every old SKU
passed = 0
for sku in sorted(old):
    if sku not in new:
        print(f"{sku} FAIL: not found in new store")
        continue
    wrong = differences(old[sku], new[sku])
    if wrong:
        for field in wrong:
            print(f"{sku} FAIL: {field} expected {old[sku][field]}, got {new[sku][field]}")
    else:
        print(f"{sku} PASS")
        passed = passed + 1

# 5. Also check the other direction: what is new but was never in the old system
extra = sorted(set(new) - set(old))
print("Extra in new store:", extra)

# 6. Summary
print(f"Passed {passed} of {len(old)} ({passed / len(old):.1%})")
