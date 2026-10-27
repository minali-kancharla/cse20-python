report_count = 0

def create_report(name, university):
    global report_count
    report_count += 1
    print(name)
    print(university)
    return report_count

details = {
    "name": ["Maya", "Minali"],
    "university": ["UCSC", "UCSD"]
}

for i in range(len(details["name"])):
    print(create_report(
        details["name"][i],
        details["university"][i]
    ))