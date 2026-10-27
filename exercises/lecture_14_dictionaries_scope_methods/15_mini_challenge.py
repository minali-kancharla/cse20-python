student = {
    "name": "Minali",
    "major": "Applied Mathematics",
    "university": "UCSC",
    "year": 1
}

reports_created = 0

def create_report(name, **details):
    global reports_created
    reports_created += 1
    print(reports_created, ". ", name)
    detail_fields = 0
    for key, value in details.items():
        print(f"{key}: {value}")
        detail_fields += 1
    return detail_fields

report_function = create_report
result = report_function(**student)
print(result)
print(type(result))