# TRY / EXCEPT = handle an error instead of stopping the script
# Real data often has bad values such as "", "N/A" or "ten".

# 1. float("ten") would crash. try catches the error
try:
    number = float("ten")
except ValueError:
    print("Not a number")


# 2. A safe converter: returns None for bad values
def to_number(text):
    try:
        return float(text)
    except ValueError:
        return None


print(to_number("25"))
print(to_number("N/A"))

# 3. Check many values and keep going after a bad one
rows = [
    {"sku": "TS-001", "qty": "5"},
    {"sku": "TS-002", "qty": "N/A"},
    {"sku": "TS-003", "qty": ""},
    {"sku": "TS-004", "qty": "0"},
]

for row in rows:
    qty = to_number(row["qty"])
    if qty is None:      # use "is None", because 0 is a real quantity
        print(row["sku"], "FAIL: bad quantity", repr(row["qty"]))
    else:
        print(row["sku"], "PASS:", qty)

# 4. A missing key raises KeyError
product = {"sku": "TS-001"}
try:
    print(product["price"])
except KeyError as error:
    print("Missing column:", error)

# Catch only the errors you expect, so real mistakes are not hidden.
