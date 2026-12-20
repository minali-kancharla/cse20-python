def even_numbers(n):
    for i in range(0, n, 2):
        yield i

g = even_numbers(10)
print(next(g))
print(next(g))
print(next(g))