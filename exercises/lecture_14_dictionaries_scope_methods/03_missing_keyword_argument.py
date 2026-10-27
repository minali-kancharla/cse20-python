def calculate_total(price, tax_rate):
    tax = price * tax_rate
    return price + tax

# purchase = {"price": 50} # outputs TypeError because there is no argument for tax_rate

purchase = {
    "price": 50,
    "tax_rate": 0.09
}

print(calculate_total(**purchase))