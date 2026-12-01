# SET = unique values, inside { }. No repeats, no fixed order.
# Very useful to find what is missing between two systems.

# 1. A set drops repeated values
barcodes = ["111", "222", "111", "333"]
unique = set(barcodes)
print(len(barcodes), "values,", len(unique), "unique")

# 2. Compare two sets
old_skus = {"TS-001", "TS-002", "TS-003"}
new_skus = {"TS-001", "TS-003", "TS-009"}

# sorted() gives a list in a fixed order, which is easier to read
print("Missing in new:", sorted(old_skus - new_skus))
print("Extra in new:", sorted(new_skus - old_skus))
print("In both:", sorted(old_skus & new_skus))
print("All SKUs:", sorted(old_skus | new_skus))

# 3. Find which values are repeated
seen = set()          # an empty set is set(), because {} is an empty dict
repeated = set()
for barcode in barcodes:
    if barcode in seen:
        repeated.add(barcode)
    seen.add(barcode)
print("Repeated barcodes:", sorted(repeated))
