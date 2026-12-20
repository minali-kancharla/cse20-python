# Arithmetic precedence (multiplication before addition)
expr_1 = 3 + 5 * 2
print("Expression 1:", expr_1)

# Comparison and Arithmetic
expr_2 = 4 * 2 > 5
print("Expression 2:", expr_2)

# Logical operators and comparisons
expr_3 = (10 > 5) and (3 == 4)
print("Expression 3:", expr_3)

# Nested parentheses altering precedence (1)
expr_4 = (2 + 3) * (4 * 2)
print("Expression 4:", expr_4)

# Complex nested parentheses (2)
expr_5 = (5 + (10 - 2)) // 3
print("Expression 5:", expr_5)

# Arithmetic, Relational, and Logical combined
expr_6 = (7 % 3 == 1) or (10 > 15)
print("Expression 6:", expr_6)

# Not operator precedence
expr_7 = not (5 == 6) and (8 >= 8)
print("Expression 7:", expr_7)

# Exponentiation, division, and modulo
expr_8 = 2 ** 3 / 4 % 2
print("Expression 8:", expr_8)