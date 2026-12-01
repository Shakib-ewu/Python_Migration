# STRING = text, inside quotes
# Old and new systems often store the same value with small differences.

title = "  Blue T-Shirt  "

# 1. Remove extra spaces at the start and end
print(title.strip())

# 2. Change the case
print(title.strip().lower())
print(title.strip().upper())

# 3. Replace part of the text
price = "$1,250.00"
print(price.replace("$", "").replace(",", ""))    # 1250.00

# 4. Split text into a list, and join a list into text
tags = "summer, sale, cotton"
tag_list = tags.split(", ")
print(tag_list)
print(" | ".join(tag_list))

# 5. Check what the text contains
sku = "TS-001"
print(sku.startswith("TS"))
print("-" in sku)

# 6. f-string: put values inside text. Note the f before the quote
qty = 5
print(f"{sku} has {qty} in stock")

# 7. Keep leading zeros: a barcode is text, not a number
barcode = "12345"
print(barcode.zfill(8))    # 00012345

# 8. QA check: compare after cleaning
old_title = "Blue T-Shirt "
new_title = "blue t-shirt"

print(old_title == new_title)                                    # False
print(old_title.strip().lower() == new_title.strip().lower())    # True
