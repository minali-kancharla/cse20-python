discount = 0.15

def calculate_discount(price):
    return f"Discount amount: ${price * discount:.2f}"

print(calculate_discount(50))
print(discount)

# Reading a global variable → no global needed.
# Reassigning a global variable inside a function → global needed.
# Creating a variable inside a function → local variable by default.