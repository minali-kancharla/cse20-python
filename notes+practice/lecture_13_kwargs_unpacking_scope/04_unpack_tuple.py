# npack a Tuple

# A tuple contains a student's name and university.

# Requirements:
# - Use exactly two parameters.
# - Use *student in the function call.
# - Print the returned result.

def student_details(name, university):
    return f"{name} attends {university}."


student = ("Maya", "UCSC")

print(student_details(*student))