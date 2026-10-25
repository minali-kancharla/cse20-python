# fix the broken calculation

def get_total(price, quantity):
    return price * quantity

total = get_total(4, 3)
print(total + 5)

# compare two functions

def show_double(number):
    print(number*12)
    # returns None because function contains print, not return

def get_double(number):
    return number * 2

print(show_double(6))
print(get_double(6))