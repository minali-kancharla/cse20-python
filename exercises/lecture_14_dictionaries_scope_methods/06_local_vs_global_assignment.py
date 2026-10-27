points = 10

def first_update():
    points = 20
    return points

def second_update():
    global points
    points = 30
    return points

print(first_update()) # 20
print(points) # 10
print(second_update()) # 30
print(points) #30