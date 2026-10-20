# functions_and_input.py

# Function 1: No parameters, returns a greeting string
def get_welcome_message():
    return "Welcome to the Python Calculator!"

# Function 2: One parameter, returns a calculation
def calculate_square(number):
    return number ** 2

# Function 3: Two or more parameters, returns formatted result
def format_user_info(name, age, city):
    return f"{name} is {age} years old and lives in {city}."

# Function 4: Demonstrates print() vs return
def demonstrate_print_vs_return(val):
    # return sends data back to the caller
    squared = val * val
    print(f"[Inside Function print()] Calculated square: {squared}")
    return squared

# --- Main Execution ---
print(get_welcome_message())

# Collecting user input and converting it
user_input = input("Enter a number to square: ")
number_val = float(user_input)

# Call function with user input
result = calculate_square(number_val)
print(f"The square of {number_val} is {result}")

# Call multi-parameter function
info = format_user_info("Alice", 25, "Seattle")
print(info)

# Demonstrate print vs return difference
final_val = demonstrate_print_vs_return(5)
print(f"[Outside Function] Received returned value: {final_val}")