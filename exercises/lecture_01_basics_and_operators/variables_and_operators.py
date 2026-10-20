a = 15
b = 4

print("Addition (+):", a + b)           # 15 + 4 = 19
print("Subtraction (-):", a - b)        # 15 - 4 = 11
print("Multiplication (*):", a * b)     # 15 * 4 = 60
print("Division (/):", a / b)           # 15 / 4 = 3.75 (always returns a float)
print("Floor Division (//):", a // b)   # 15 // 4 = 3 (discards the remainder)
print("Modulo (%):", a % b)             # 15 % 4 = 3 (returns only the remainder)
print("Exponentiation (**):", a ** b)   # 15 ^ 4 = 50625

length = 12.5
width = 5.0

area = length * width
perimeter = 2 * (length + width)

print("Rectangle Dimensions:", length, "x", width)
print("Area:", area)
print("Perimeter:", perimeter)

fahrenheit = 98.6

# Calculation using standard division
celsius = (fahrenheit - 32) * (5 / 9)

print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")

total_seconds = 7385

# 1 hour = 3600 seconds
hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600

# 1 minute = 60 seconds
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

print(f"{total_seconds} seconds = {hours}h {minutes}m {seconds}s")

