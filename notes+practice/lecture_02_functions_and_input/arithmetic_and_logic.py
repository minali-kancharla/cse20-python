a = 15
b = 4

addition = a + b             # 15 + 4 = 19
subtraction = a - b          # 15 - 4 = 11
multiplication = a * b       # 15 * 4 = 60
division = a / b             # 15 / 4 = 3.75 (returns a float)
floor_division = a // b      # 15 // 4 = 3 (discards remainder)
modulo = a % b               # 15 % 4 = 3 (returns remainder)
exponentiation = a ** b      # 15 ** 4 = 50625

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Floor Division:", floor_division)
print("Modulo:", modulo)
print("Exponentiation:", exponentiation)


# Area and Perimeter of a Rectangle
length = 12.5
width = 5.0

rect_area = length * width
rect_perimeter = 2 * (length + width)

print("\n--- Rectangle Calculation ---")
print(f"Area: {rect_area}")
print(f"Perimeter: {rect_perimeter}")

# Convert Fahrenheit to Celsius: C = (F - 32) * (5 / 9)
fahrenheit = 98.6
celsius = (fahrenheit - 32) * (5 / 9)

print("\n--- Temperature Conversion ---")
print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")

# Convert Total Seconds into Hours, Minutes, and Seconds
total_seconds = 7385

hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

print("\n--- Time Conversion ---")
print(f"{total_seconds} seconds = {hours}h {minutes}m {seconds}s")


print("\n--- Type Conversions ---")
# Converting strings to numbers
age_str = "17"
age_int = int(age_str)
price_str = "14.99"
price_float = float(price_str)

# Converting numbers to strings
score = 95
score_str = str(score)

print(f"Converted Int: {age_int} (Type: {type(age_int)})")
print(f"Converted Float: {price_float} (Type: {type(price_float)})")
print(f"Converted String: {score_str} (Type: {type(score_str)})")

# Boolean and Logical Operators

num = 15
div_a = 3
div_b = 5