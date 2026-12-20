students = {
    "Maya": {"math": 90, "english": 85},
    "Alex": {"math": 88, "english": 92},
    "Jordan": {"math": 76, "english": 80}
}

print(f"Maya's math grade: {students['Maya']['math']}")
students['Jordan']['english'] = 87
students["Alex"]["science"] = 95

for name, grades in students.items():
    average = sum(grades.values()) / len(grades)
    print(f"{name}: {average}")