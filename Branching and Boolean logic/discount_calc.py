# Ask for a purchase total. Apply a 20% discount for totals of at least $100, a 10% discount for totals of at least $50, and no discount otherwise. Print the discount amount and final price.
# Requirements: Use if-elif-else and arithmetic.

total = int(input("purchase total: "))

if total >= 100:
    discount = total * 0.2
    total = total * 0.8
elif total >= 50:
    discount = total * 0.1
    total = total * 0.9

print(f"Discount amount: ${discount:.2f}")
print(f"Final price: ${total:.2f}")
