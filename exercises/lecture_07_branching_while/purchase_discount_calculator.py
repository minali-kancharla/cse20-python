# Ask for a purchase total. Apply a 20% discount for totals of at least $100, a 10% discount for totals of at least $50, and no discount otherwise. Print the discount amount and final price.
# Requirements: Use if-elif-else and arithmetic.

total = float(input("purchase total: "))

if total >= 100:
    discount = total * 0.20
elif total >= 50:
    discount = total * 0.10
else:
    discount = 0

final_price = total - discount

print(f"discount amount: ${discount:,.2f}")
print(f"final price: ${final_price:,.2f}")