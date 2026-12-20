course = {
    "course_name": "CSE 20",
    "units": 5
}

def describe_course(course_name, units):
    return f"{course_name} is worth {units} units."

print(describe_course(**course))