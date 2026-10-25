# Rectangle calculator

def rectangle_area(length, width):
    area = length * width
    return area

print(rectangle_area(5, 3)) # 15
print(rectangle_area(10, 2)) # 20

# length and width are parameters and the number vlaues are arguments.

# predict parameter binding

def subtract(a, b):
    return a - b

print(subtract(10, 3)) # 7
print(subtract(3, 10)) # -7
# changing the argument order changes the result because (10, 3) executes 10-3 whereas (3, 10) executes 3-10.