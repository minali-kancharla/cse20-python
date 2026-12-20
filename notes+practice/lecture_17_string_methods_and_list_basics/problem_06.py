def modify_list(l):
    l[1] = 100
    l = l + [200, 300]
    return l

print(modify_list([1, 2, 3, 4]))
# [1, 100, 3, 4, 200, 300]