# IF = run code only when something is true
# The indented lines (4 spaces) belong to the if.

qty = 3

# 1. if / elif / else. Only the FIRST true block runs.
if qty == 0:
    print("Out of stock")
elif qty < 5:
    print("Low stock")
else:
    print("In stock")

# 2. Comparisons
#    ==  equal          !=  not equal
#    >   bigger         <   smaller
#    >=  bigger/equal   <=  smaller/equal
# One "=" saves a value. Two "==" compares.

# 3. Combine conditions: and, or, not
price = 25
if qty > 0 and price > 0:
    print("Can be sold")

if qty == 0 or price == 0:
    print("Check this product")

# 4. Empty things count as False
barcode = ""
if not barcode:
    print("Barcode is missing")

# 5. QA style check: expected vs actual
expected = "25.00"
actual = "25.0"

if expected == actual:
    print("PASS")
else:
    print("FAIL: text is different")

# Same values compared as numbers
if float(expected) == float(actual):
    print("PASS: numbers match")
