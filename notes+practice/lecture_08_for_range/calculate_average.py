# Ask how many numbers the user wants to enter, then collect that many numbers. Calculate and print their average using a running total.

a = int(input("how many numbers do you want to enter: "))
b = []

for i in range(a):
    b.append(int(input("enter number: ")))

avg = sum(b) / a

print(f"avg of entered values: {avg}")