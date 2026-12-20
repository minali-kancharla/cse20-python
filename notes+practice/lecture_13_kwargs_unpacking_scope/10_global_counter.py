# Global Counter
#
# Create a global variable count = 0.
#
# Define increase_count().
#
# Requirements:
# - Use global count.
# - Increase count by 1.
# - Return the updated count.
#
# Call the function three times and print each result.
#
# Expected results:
# 1
# 2
# 3

count = 0

def increase_count():
    global count
    count += 1
    return count

print(increase_count())
print(increase_count())
print(increase_count())