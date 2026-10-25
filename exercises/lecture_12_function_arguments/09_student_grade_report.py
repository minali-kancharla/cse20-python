# Student Grade Report
#
# Define a function called grade_report(name, *grades, passing_grade=60).
#
# The function should:
# 1. Calculate the average of all grades.
# 2. Count how many grades meet or exceed passing_grade.
# 3. Return a string containing the student's name, average,
#    and number of passing grades.
#
# Requirements:
# - Use *grades to accept any number of grades.
# - Use a for loop to calculate the total.
# - Use a for loop to count passing grades.
# - Use passing_grade=60 as a default parameter.
# - Do not use sum() or len() for the main calculations.


def grade_report(name, *grades, passing_grade=60):
    if len(grades) == 0:
        return f"No grades provided for {name}"

    total = 0
    for grade in grades:
        total += grade

    average = total / len(grades)
    
    passing_count = 0
    for grade in grades:
        if grade >= passing_grade:
            passing_count += 1

    return f"Student: {name}\nAverage: {average:.2f}\nPassing grades: {passing_count}"      

print(grade_report("Maya", 80, 90, 50))
print(grade_report("Alex", 70, 75, 80, passing_grade=75))
print(grade_report("Sam"))