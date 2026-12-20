# Inspect Namespaces
#
# Create a global variable university = "UCSC".
#
# Define a function called inspect_values(student).
#
# Inside the function:
# - Create a local variable year = 1.
# - Print locals().
# - Return student.
#
# Then:
# - Store globals() in a variable called namespace.
# - Print namespace["university"].

university = "UCSC"

def inspect_values(student):
    year = 1
    print(locals())
    return student
    
namespace = globals()

print(inspect_values("Maya"))
print(namespace["university"])