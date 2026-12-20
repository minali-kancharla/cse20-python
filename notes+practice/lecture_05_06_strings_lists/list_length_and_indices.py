# Print the list length, the first index, and the last index. Then use a loop to print every valid index.
# Finally, modify the program to handle an empty list without trying to access an invalid index.

val = []

while True:
    user_input = input("enter a number ('done' to finish): ")
    if user_input == "done":
        break
    val.append(int(user_input))

length = len(val)
print("Length:", length)

if length > 0:
    first = val[0]
    last = val[-1]

    print("First value:", first)
    print("Last value:", last)

    for j in range(len(val)):
        print([j], val[j])
else:
    print("The list is empty.")
