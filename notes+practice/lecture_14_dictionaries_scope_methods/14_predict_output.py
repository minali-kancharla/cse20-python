total = 5

def add_total(value):
    total = value + 2
    return total

def get_total():
    return total

def change_total(value):
    global total
    total = value

print(add_total(3)) # 5
print(get_total()) # 5
change_total(20) # no output
print(get_total()) # 20

print(total) # 20