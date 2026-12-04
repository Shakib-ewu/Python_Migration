# SORTING and COUNTING

from collections import Counter

# 1. sorted() returns a new list. The original does not change
quantities = [5, 0, 12, 3]
print(sorted(quantities))
print(sorted(quantities, reverse=True))
print(quantities)

# 2. Text is sorted character by character, so "100" comes before "9"
numbers_as_text = ["10", "9", "100"]
print(sorted(numbers_as_text))
print(sorted(numbers_as_text, key=int))    # compare them as numbers

products = [
    {"sku": "TS-001", "vendor": "Acme", "price": 25},
    {"sku": "TS-002", "vendor": "Bolt", "price": 10},
    {"sku": "TS-003", "vendor": "Acme", "price": 40},
]


# 3. To sort dicts, key= says which value to compare
def get_price(product):
    return product["price"]


for product in sorted(products, key=get_price):
    print(product["sku"], product["price"])

# 4. lambda = a tiny function written in one line
by_vendor = sorted(products, key=lambda p: (p["vendor"], p["price"]))
print([p["sku"] for p in by_vendor])    # by vendor, then by price

# 5. min and max use key= too
print("Cheapest:", min(products, key=get_price)["sku"])
print("Most expensive:", max(products, key=get_price)["sku"])

# 6. Counter counts how many times each value appears
counts = Counter(p["vendor"] for p in products)
for vendor, count in counts.most_common():
    print(vendor, count)
