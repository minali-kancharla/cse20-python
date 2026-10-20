age = 17                  # int (integer)
gpa = 3.85                # float (floating-point number)
username = "CodeWizard"   # str (string)
is_online = True          # bool (boolean)

print(age, type(age))
print(gpa, type(gpa))
print(username, type(username))
print(is_online, type(is_online))

# Creating and inspecting a list
hobbies = ["coding", "gaming", "music", "hiking"]
print("List:", hobbies)
print("Type:", type(hobbies))

# Creating and inspecting a dictionary
user_profile = {
    "username": "CodeWizard",
    "level": 12,
    "premium_member": False
}
print("Dictionary:", user_profile)
print("Type:", type(user_profile))

# Demonstrating int vs float
num_int = 10
num_float = 10.0

print("Value:", num_int, "| Type:", type(num_int))
print("Value:", num_float, "| Type:", type(num_float))

# Even though their numerical values are equal, their internal types differ:
print("Are they equal in value?", num_int == num_float)      # True
print("Are they the exact same type?", type(num_int) == type(num_float))  # False