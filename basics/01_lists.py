# LIST = many values in order, inside [ ]

skus = ["TS-001", "TS-002", "TS-003"]

# 1. Read items. Counting starts at 0, not 1.
print(skus[0])      # first item
print(skus[1])      # second item
print(skus[-1])     # last item

# 2. How many items?
print(len(skus))

# 3. Add, change, remove
skus.append("TS-004")     # add to the end
skus[0] = "TS-100"        # change the first item
skus.remove("TS-002")     # remove by value
print(skus)

# 4. Is something in the list? Gives True or False
print("TS-003" in skus)
print("TS-999" in skus)

# 5. Take a part of the list (a "slice")
print(skus[0:2])    # items 0 and 1 (2 is NOT included)

# 6. Useful with numbers
prices = [25, 20, 40]
print(sorted(prices))     # smallest to biggest
print(sum(prices))        # total
print(min(prices), max(prices))
