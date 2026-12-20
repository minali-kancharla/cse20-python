# Student Profile Report
#
# Requirements:
# 1. Increment report_count every time create_report() is called.
# 2. Use global report_count to modify the global counter.
# 3. Print the report number.
# 4. Print the student's name.
# 5. Loop through details and print every key-value pair.
# 6. Return the number of details provided.


report_count = 0


def create_report(name, **details):
    global report_count
    report_count += 1

    print(f"Report number: {report_count}")
    print(f"Student name: {name}")

    for key, value in details.items():
        print(f"{key}: {value}")

    return len(details)

print(create_report(
    "Maya",
    major="Applied Math",
    university="UCSC",
    year=1
))

print(create_report(
    "Minali",
    course="MATH 19B",
    grade=98
))

student = {
    "major": "Applied Math",
    "university": "UCSC",
    "year": 1
}

print(create_report("Maya", **student))