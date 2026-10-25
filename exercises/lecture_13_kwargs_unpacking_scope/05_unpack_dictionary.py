# Unpack a Dictionary
#
# Define a function called course_info(course, units).
#
# Return a sentence describing the course and its units.
#
# Create this dictionary:
# course = {"course": "CSE 20", "units": 5}
#
# Pass the dictionary into the function using **.
#
# Requirements:
# - Return a formatted string.
# - Use **course in the function call.
# - Print the returned result.

def course_info(course, units):
    return f"{course} is worth {units} units."

course = {"course": "CSE 20", "units": 5}

print(course_info(**course))