# Ask the user for an integer and search for it in a list of at least eight numbers. Print "Found" if it exists and "Not found" otherwise.

a = int(input("how many values do you want to enter: "))
b = []

for i in range(a):
    c = int(input("value: "))
    b.append(c)

x = ""
while x != "found":
    d = int(input("guess value: "))
    if d in b:
        x = "found"
        print("found")
    else:
        print("not found, try again: ")