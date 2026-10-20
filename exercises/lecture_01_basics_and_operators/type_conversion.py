# Converting strings to numbers
age_str = "17"
age_int = int(age_str)               # Converts string to int -> 17

price_str = "14.99"
price_float = float(price_str)       # Converts string to float -> 14.99

# Converting numbers to strings
score = 95
score_str = str(score)               # Converts int to string -> "95"

print(f"Age type: {type(age_int)}, Price type: {type(price_float)}, Score type: {type(score_str)}")

print("--- Rectangle Area Calculator ---")

# Collect two numerical inputs as strings
length_input = input("Enter the length: ")
width_input = input("Enter the width: ")

# Convert the inputs from strings to floats
length = float(length_input)
width = float(width_input)

# Calculate the result
area = length * width

print(f"The area of the rectangle is {area}")

invalid_input = "hello"

try:
    # This will fail because "hello" is not a valid number
    number = int(invalid_input)
except ValueError as e:
    print(f"Error caught: {e}")
    print(f"'{invalid_input}' cannot be converted into an integer.")