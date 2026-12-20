# Standard Precedence (Multiplication before Addition)
result_1 = 2 + 3 * 4
print("Expression 1 (2 + 3 * 4):", result_1)


# Using Parentheses to Change Precedence
result_2 = (2 + 3) * 4
print("Expression 2 ((2 + 3) * 4):", result_2)


# Exponentiation Associativity (Right-to-Left)
result_3 = 2 ** 3 ** 2
print("Expression 3 (2 ** 3 ** 2):", result_3)


# Multiplication and Division Left-to-Right Associativity
result_4 = 10 / 2 * 5
print("Expression 4 (10 / 2 * 5):", result_4)


# Floor Division and Multiplication
result_5 = 17 // 5 * 2
print("Expression 5 (17 // 5 * 2):", result_5)


# Modulo and Exponentiation
result_6 = 2 ** 3 % 3
print("Expression 6 (2 ** 3 % 3):", result_6)


# Complex Mix without Parentheses
result_7 = 10 + 20 // 5 * 2 - 3
print("Expression 7 (10 + 20 // 5 * 2 - 3):", result_7)


# Complex Mix with Parentheses Changing the Outcome
result_8 = (10 + 20) // (5 * 2) - 3
print("Expression 8 ((10 + 20) // (5 * 2) - 3):", result_8)