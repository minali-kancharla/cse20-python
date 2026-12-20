students = [
    ["Alex", 90, 85, 92],
    ["Sam", 80, 95, 88],
    ["Jordan", 88, 92, 90]
]

highest = 0
top_student = ""

for key, values in enumerate(students):
    name = values[0]
    grades = values[1:]

    average = sum(grades) / len(grades)

    print(f"{name}'s average score: {average}")

    if average > highest:
        highest = average
        top_student = name

print(f"Highest average: {top_student} ({highest})")