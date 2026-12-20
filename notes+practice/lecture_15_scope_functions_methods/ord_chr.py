def to_upper(ch):
    if "a" <= ch <= "z":
        return chr(ord(ch) - 32)
    else:
        return ch


print(to_upper("g"))
print(to_upper("G"))
print(to_upper("7"))