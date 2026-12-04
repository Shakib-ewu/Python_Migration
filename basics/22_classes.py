# CLASS = your own type. It keeps data and functions together

from dataclasses import dataclass


# @dataclass writes the setup code for you
@dataclass
class Product:
    sku: str
    title: str
    price: float
    qty: int = 0            # default value

    # A function inside a class is a "method". self = this product
    def is_in_stock(self):
        return self.qty > 0

    def problems(self):
        found = []
        if not self.title.strip():
            found.append("no title")
        if self.price <= 0:
            found.append("bad price")
        return found


# 1. Create objects
hoodie = Product("TS-001", "Red Hoodie", 25.0, 5)
cap = Product(sku="TS-002", title="", price=0)

# 2. Read and change values with a dot
print(hoodie.title, hoodie.price)
hoodie.qty = hoodie.qty - 1
print("Qty now:", hoodie.qty)

# 3. Call methods
print(hoodie.is_in_stock(), cap.is_in_stock())

# 4. A dataclass prints in a readable way
print(cap)

# 5. Two objects are equal when all their values are equal
first = Product("TS-009", "Bag", 40.0, 2)
second = Product("TS-009", "Bag", 40.0, 2)
print("Equal:", first == second)

# 6. Check many products
for product in [hoodie, cap]:
    problems = product.problems()
    if problems:
        print(product.sku, "FAIL:", ", ".join(problems))
    else:
        print(product.sku, "PASS")
