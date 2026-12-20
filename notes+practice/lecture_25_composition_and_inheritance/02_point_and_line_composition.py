class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Line:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2

p1 = Point(2, 3)
p2 = Point(5, 8)

print(p1.x, p2.y)