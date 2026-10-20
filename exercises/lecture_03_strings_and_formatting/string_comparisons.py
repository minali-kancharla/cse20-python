str_a = "apple"
str_b = "banana"

print(f"'{str_a}' == '{str_b}': {str_a == str_b}")
print(f"'{str_a}' != '{str_b}': {str_a != str_b}")
print(f"'{str_a}' < '{str_b}': {str_a < str_b}")   # 'a' comes before 'b' in ASCII/Unicode

upper_str = "Python"
lower_str = "python"

print(f"'{upper_str}' == '{lower_str}': {upper_str == lower_str}")  # False because 'P' != 'p'

# Comparing after converting to lowercase
print(f"Normalized comparison: {upper_str.lower() == lower_str.lower()}") # True

# Using ord() to compare character code points
char_1 = 'A'
char_2 = 'a'
print(f"ord('{char_1}') = {ord(char_1)}")
print(f"ord('{char_2}') = {ord(char_2)}")
print(f"Is ord('A') < ord('a')? {ord(char_1) < ord(char_2)}")

# Program asking for two strings and reporting equality
user_str1 = "Hello"
user_str2 = "hello"

if user_str1 == user_str2:
    print(f"'{user_str1}' and '{user_str2}' are strictly equal.")
else:
    print(f"'{user_str1}' and '{user_str2}' are NOT strictly equal (due to case sensitivity).")
    
if user_str1.lower() == user_str2.lower():
    print(f"However, they are equal when ignoring case!")