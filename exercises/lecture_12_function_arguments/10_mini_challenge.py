# Shopping Receipt

# First, check whether this parameter arrangement is valid Python.
# If it is not, fix the definition before implementing the function.
#
# Your completed function should:
# 1. Accept a customer's name.
# 2. Accept any number of item prices.
# 3. Use a default tax rate of 10%.
# 4. Calculate the subtotal.
# 5. Calculate the tax.
# 6. Calculate the final total.
# 7. Return a string showing the customer's name,
#    subtotal, tax, and final total.
#
# Requirements:
# - Use a loop to calculate the subtotal.
# - Do not use sum(prices).
# - Return the receipt as a string.
# - Test multiple prices and a different tax rate.
# - Decide how to handle a receipt with no prices.

def create_receipt(customer, *prices, tax_rate=0.1):
    if not prices:
        return f"No prices provided for {customer}."

    subtotal = 0
    for price in prices:
        subtotal += price
    
    tax = subtotal * tax_rate
    final_total = subtotal + tax

    return (
        f"Customer: {customer}\n"
        f"Subtotal: ${subtotal:.2f}\n"
        f"Tax ({tax_rate * 100:.0f}%): ${tax:.2f}\n"
        f"Final total: ${final_total:.2f}"
    )

# test
print("----")
print(create_receipt(
    "Minali", 23, 43.4, 12, 2, 2.4, 22, 4.99, 3,
    tax_rate=0.07
))
print("----")
print(create_receipt("Alex", 10, 20, 30))
print("----")
print(create_receipt("Sam"))
print("----")
