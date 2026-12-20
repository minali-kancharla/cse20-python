def check_pin_code(code):
    if (len(code) >= 8
        and any(char.isdigit() for char in code)
        and any(char.isupper() for char in code)
        and " " not in code):
        return "Valid"
    else:
        return "Invalid"


print(check_pin_code("Hello123"))
print(check_pin_code("hello123"))
print(check_pin_code("Hello 12"))
print(check_pin_code("Hi12"))