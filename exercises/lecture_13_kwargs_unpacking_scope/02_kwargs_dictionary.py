# Build a Dictionary with kwargs
#
# Define a function called create_profile(**details).
#
# Return the dictionary of details.
#
# Test the function with:
# - name="Alex"
# - age=18
# - university="UCSC"
# - major="Mathematics"
#
# Then print:
# 1. The entire dictionary.
# 2. The value associated with "age".
# 3. The value associated with "major".
# 4. The type of the returned object.

def create_profile(**details):
    return details


profile = create_profile(
    name="Alex",
    age=18,
    university="UCSC",
    major="Mathematics"
)

print(profile)
print(profile["age"])
print(profile["major"])
print(type(profile))