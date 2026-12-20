def double(n):
    return n * 2

def add_three(n):
    return n + 3

def apply_twice(func, x):
    return func(func(x))


print(apply_twice(double, 2))
print(apply_twice(add_three, 2))