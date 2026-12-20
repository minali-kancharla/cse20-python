# Create a function student_info(name, major, year) that returns a sentence describing the student.
# 1. Create a dictionary with the keys "name", "major", and "year".
# 2. Call the function by unpacking the dictionary with **.
# 3. Print the returned sentence
# 4. Try calling the function without ** and observe the error.

def student_info(name, major, year):
    return f"{name} studies {major} as a {year} year."

student = {
    "name": "Maya",
    "major": "Applied Math",
    "year": "first"
}

print(student_info(**student))