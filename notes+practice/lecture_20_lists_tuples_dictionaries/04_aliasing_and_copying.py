import copy 
original = [[1, 2], [3, 4]]
alias = original
shallow = original.copy()
deep = copy.deepcopy(original)

alias[0][0] = 100
shallow[0][1] = 200
deep[1][0] = 300

print("Original:", original)
print("Alias:", alias)
print("Shallow:", shallow)
print("Deep:", deep)