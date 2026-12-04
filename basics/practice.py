# Write your code under each task. Then run:  python practice.py

# Task 1: Print every even number from 1 to 20.


# Task 2: Make a list of 4 colors. Add one more, then print the list and its length.


# Task 3: Make a dict for one product with title, price and qty.
#         Change the price, then print the whole dict.


# Task 4: Use the list below. Print "PASS" or "FAIL" for each price
#         (FAIL if the price is 0 or less).
prices = [25, 0, 40, -5]


# Task 5: Use the list below. Collect the SKUs with qty 0 into a new list and print it.
stock = [
    {"sku": "A1", "qty": 3},
    {"sku": "A2", "qty": 0},
    {"sku": "A3", "qty": 0},
]


# Task 6: Clean this title (no extra spaces, all lowercase) and print it.
messy_title = "   RED Hoodie  "


# Task 7: Write a function total_value(price, qty) that returns price * qty.
#         Print the result for price 25 and qty 4.


# Task 8: Use the sets below. Print the SKUs that are missing in new_skus.
old_skus = {"A1", "A2", "A3"}
new_skus = {"A1", "A3"}


# Task 9: Add up the numbers below. Skip any value that is not a number.
values = ["5", "N/A", "3", ""]


# Task 10: Use an f-string to print "Blue Cap: 10.50" from the values below.
cap_title = "Blue Cap"
cap_price = 10.5


# Task 11: Use a while loop to count down from 5 to 1.


# Task 12: In one line, make a list of the prices above 20.
all_prices = [15, 30, 8, 55]


# Task 13: Sort the list below from highest to lowest qty and print it.
shelf = [
    {"sku": "B1", "qty": 4},
    {"sku": "B2", "qty": 11},
    {"sku": "B3", "qty": 7},
]


# Task 14: Turn the JSON text below into a dict and print the sku.
json_text = '{"sku": "C1", "qty": 2}'


# Task 15: How many days are between the two dates below?
start = "2025-11-01"
end = "2025-11-13"


# Task 16: Unpack the tuple below into three variables and print each one.
item = ("D1", "Green Bag", 40)


# Task 17: Use a regex to print only the codes that are exactly 4 digits.
codes = ["1234", "12A4", "99", "5678"]


# Task 18: Write the three SKUs below to a text file, one per line.
#          Then read the file and print how many lines it has.
file_skus = ["E1", "E2", "E3"]


# Task 19: Make a dataclass Book with title and price. Create one and print it.


# Task 20: Write a function is_even(number). Check it with two assert lines,
#          one for an even number and one for an odd number.


# Task 21: Use pandas to print the names that are in both tables.
#          (Add "import pandas as pd" first.)
table_a = {"name": ["Pen", "Cup", "Bag"]}
table_b = {"name": ["Cup", "Bag", "Hat"]}
