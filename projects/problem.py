def print_shapes(x):
    for i in range(x):
        solid = '*' * x
        
        if i == 0 or i == x - 1:
            hollow = '*' * x
        else:
            hollow = '*' + ' ' * max(0, x - 2) + '*'
            
        print(f"{solid} {hollow}")


def sqaure(x):
    print(('*' * x) + " " + ('*' * x))
    for j in range(x-2):
        print(('*' * x) + (" " + '*' + (" " * (x - 2)) + '*'))
    print(('*' * x) + " " + ('*' * x))
        
    return ""

sqaure(5)
print_shapes(5)