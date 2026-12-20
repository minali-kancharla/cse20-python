def countdown(n):
    for i in range(n, 0, -1):
        yield i

for n in countdown(5):
    print(n)