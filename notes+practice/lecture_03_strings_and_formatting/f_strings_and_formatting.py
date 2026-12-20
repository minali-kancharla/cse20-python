item_name = "Wireless Headphones"
price = 79.993
tax_rate = 0.085  # 8.5%

# Formatting decimal to 2 places and percentage to 1 decimal place
formatted_price = "${:.2f}".format(price) # can be written using .format() as well
formatted_tax = f"{tax_rate * 100:.1f}%"

# Receipt summary using \n (newline) and \t (tab)
receipt = (
    f"--- ORDER RECEIPT ---\n"
    f"\tItem: {item_name}\n"
    f"\tPrice: {formatted_price}\n"
    f"\tTax Rate: {formatted_tax}\n"
    f"---------------------"
)

print(receipt)