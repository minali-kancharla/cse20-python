# Print the integers from 1 through 30, but skip every number divisible by 3.
# Requirement: Use continue, not a compound if-else that prints all other numbers.
b = []

for i in range(1, 31):
    if i % 3 == 0:
        continue
    b.append(i)

print(b)