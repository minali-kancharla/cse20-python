# Function Call Counter
#
# Create a global variable count = 0.
#
# Define sum1(a, b).
#
# Each time sum1() is called:
# 1. Increment count.
# 2. Print "Function called:" followed by count.
# 3. Return a + b.


count = 0

def sum1(a, b):
    global count
    count += 1
    print(f"function called: {count}")
    return a + b

print(sum1(4, 5))
print(sum1(10, 20))