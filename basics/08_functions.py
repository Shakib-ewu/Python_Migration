# FUNCTION = a named block of code that you can run many times
# def creates it. Writing its name with ( ) runs it.


# 1. A function with no input
def say_hello():
    print("Hello")


say_hello()


# 2. A function with input (called "parameters")
def show_stock(sku, qty):
    print(f"{sku}: {qty}")


show_stock("TS-001", 5)
show_stock("TS-002", 0)


# 3. return gives a value back, so you can save it
def clean_price(text):
    return float(text.replace("$", "").replace(",", ""))


price = clean_price("$1,250.00")
print(price)


# 4. Default value: used when you do not pass one
def stock_status(qty, low_limit=5):
    if qty <= 0:
        return "Out of stock"
    if qty < low_limit:
        return "Low stock"
    return "In stock"


print(stock_status(0))
print(stock_status(3))
print(stock_status(3, low_limit=2))


# 5. QA style: one function, many checks
def compare(name, expected, actual):
    if expected == actual:
        print("PASS:", name)
    else:
        print(f"FAIL: {name}: expected {expected}, got {actual}")


compare("price", clean_price("$25.00"), clean_price("25"))
compare("qty", 8, 6)
