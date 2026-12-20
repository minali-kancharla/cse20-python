squares = (i ** 2 for i in range(1, 11))

print(type(squares))

print(next(squares))
print(next(squares))

for num in squares:
    print(num)
