# Print All Keyword Details
#
# Define a function called print_details(**kwargs).
#
# Loop through the dictionary and print each key and value.
#
# Example call:
# print_details(name="Maya", major="Applied Math", year=1)
#
# Expected output:
# name: Maya
# major: Applied Math
# year: 1
#
# Requirements:
# - Use a for loop.
# - Use .items() to access keys and values.
# - Do not manually print each key separately.

def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
    return kwargs

profile = print_details(
    name="Alex",
    age=18,
    university="UCSC",
    major="Mathematics"
)

print(profile)
