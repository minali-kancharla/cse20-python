# document your function

def calculate_discount(price, discount_percent):
    '''
    purpose: to calculate the total amount with discount
    parameter: price, discount_percentage
    return value: 20 when price is 50 and discount_percent is 40
    '''
    total = price * (1 - discount_percent * 0.01)
    return total

print(calculate_discount(50, 40))

# improve abstraction

def calculate_total_with_tax(price, tax_percentage):
    total = price + (tax_percentage * 0.01 * price)
    return total

print(calculate_total_with_tax(50, 4))