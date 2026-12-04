# REGEX = a pattern that describes what text should look like

import re

# \d = one digit, {12} = exactly 12 times
# r"..." keeps the backslash as it is
# fullmatch = the WHOLE text must fit the pattern

# 1. Is each barcode exactly 12 digits?
barcodes = ["012345678905", "12345678905", "ABC345678905", "012345678905 "]
for barcode in barcodes:
    result = "PASS" if re.fullmatch(r"\d{12}", barcode) else "FAIL"
    print(repr(barcode), result)

# 2. SKU format: TS, a dash, then 3 digits
for sku in ["TS-001", "TS-1", "ts-002"]:
    print(sku, bool(re.fullmatch(r"TS-\d{3}", sku)))

# 3. findall: pull every match out of a longer text
message = "Failed rows: TS-001, TS-014 and TS-203"
print(re.findall(r"TS-\d{3}", message))

# 4. sub: replace. \D = anything that is NOT a digit
messy = " 0123-4567 8905 "
print(re.sub(r"\D", "", messy))

# 5. \s+ = one or more spaces
print(re.sub(r"\s+", " ", "Red    Hoodie   Large"))

# 6. Groups ( ) let you take parts of a match. S|M|L means S or M or L
match = re.fullmatch(r"(TS-\d{3})-(S|M|L)", "TS-001-M")
if match:
    print("Product:", match.group(1), "| Size:", match.group(2))

# 7. zfill adds zeros on the left until the text has the length you want
print("12345678905".zfill(12))
