# F-STRING = put values inside text. Write f before the quote, { } around a value

sku = "TS-001"
price = 25.5
qty = 4

# 1. Basic
print(f"{sku} costs {price} and we have {qty}")

# 2. You can calculate inside { }
print(f"Total value: {price * qty}")

# 3. :.2f means two decimal places, good for money
print(f"Price: {price:.2f}")

# 4. {name=} prints the name and the value, handy when debugging
print(f"{qty=}")

# 5. !r shows the quotes, so hidden spaces become visible
title = "Red Hoodie "
print(f"Title is {title!r}")

# 6. Line up columns: <10 = left side of 10 spaces, >5 = right side of 5 spaces
stock = {"TS-001": 5, "TS-002": 120, "TS-003": 0}
print(f"{'SKU':<10}{'QTY':>5}")
for sku, qty in stock.items():
    print(f"{sku:<10}{qty:>5}")

# 7. Percentage: .1% multiplies by 100 and adds %
passed = 47
total = 50
print(f"Match rate: {passed / total:.1%}")
