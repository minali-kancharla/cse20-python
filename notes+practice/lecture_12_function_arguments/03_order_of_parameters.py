# Order of Parameters
#
# Define a function called book_info(title, author, year=2026).
#
# It should return a string in this format:
# "Python Basics by Alex (2026)"
#
# Requirements:
# - title and author are required.
# - year defaults to 2026.
# - Allow the caller to provide a different year.
# - Test both the default and a custom year.


def book_info(title, author, year=2026):
    return f"{title} by {author} ({year})"


print(book_info("Python Basics", "Alex")) # Python Basics by Alex (2026)
print(book_info("Python Basics", "Alex", 2024)) # Python Basics by Alex (2024)
