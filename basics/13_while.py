# WHILE = repeat code as long as something is True

# 1. Count to 3
number = 1
while number <= 3:
    print(number)
    number = number + 1     # without this line the loop never ends

# 2. Work through a queue until it is empty
queue = ["TS-001", "TS-002", "TS-003"]
while queue:                # an empty list counts as False
    sku = queue.pop(0)      # take out the first item
    print("Checking", sku, "| left:", len(queue))

# 3. Read data page by page, the way many store APIs send it
pages = [["TS-001", "TS-002"], ["TS-003", "TS-004"], ["TS-005"]]
all_skus = []
page = 0
while page < len(pages):
    all_skus.extend(pages[page])    # extend adds every item, append adds one
    page = page + 1
print(len(all_skus), "SKUs:", all_skus)

# 4. break stops the loop. continue jumps to the next turn
barcodes = ["111", "", "333", "STOP", "555"]
position = 0
while position < len(barcodes):
    barcode = barcodes[position]
    position = position + 1     # move first, so continue cannot loop forever
    if barcode == "STOP":
        break
    if not barcode:
        continue
    print("Barcode:", barcode)

# 5. Try again, but only a limited number of times
attempt = 0
connected = False
while not connected and attempt < 3:
    attempt = attempt + 1
    print("Attempt", attempt)
    connected = attempt == 2    # pretend the second try works
print("Connected:", connected)
