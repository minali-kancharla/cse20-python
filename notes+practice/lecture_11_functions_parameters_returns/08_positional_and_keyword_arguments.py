# student information

def student_info(name, major, year="Freshman"):
    return (f"{name} is a {year} majoring in {major}.")
    
print(student_info("Mina", "Data Science"))
print(student_info("Alex", "Economics", "Sophomore"))
print(student_info(name="Riya", major="Applied Math"))
print(student_info(major="Computer Science", name="Leo", year="Junior"))

# valid and invalid calls

def divide(numerator, denominator):
    return numerator / denominator

print(divide(10, 2)) # 5
print(divide(denominator=2, numerator=10)) # 5
print(divide(10, denominator=2)) # 5
#print(divide(numerator=10, 2)) # Invalid, positional argument follows keyword argument