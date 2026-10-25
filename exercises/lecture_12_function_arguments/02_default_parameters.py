# Default Parameters
#
# Define a function called calculate_total(price, quantity=1).
#
# The function should return price multiplied by quantity.
#
# Requirements:
# - price is required.
# - quantity has a default value of 1.
# - Test the function with and without quantity.


def calculate_total(price, quantity=1):
    total = price * quantity
    return f"${total:.2f}"
    
print(calculate_total(5)) # $5.00
print(calculate_total(5, 4)) # $20.00
print(calculate_total(12.5, 2)) # $25.00