# Count how many integers from 1 through 200 are divisible by either 3 or 7.
# Print the count, not the numbers.

count = 0

for i in range(1, 201):
    if i % 3 == 0 or i % 7 == 0:
        count += 1

print(f"count: {count}")