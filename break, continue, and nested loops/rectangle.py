# Input a number of rows and columns. Use nested loops to print a rectangle of * characters.

x = int(input("rows: "))
y = int(input("columns: "))

for i in range(x):
    for j in range(y):
        print("*", end=" ")
    print()