'''
Repeatedly ask the user for an integer. Add each input to a running total. Stop when the user enters 0, then print the total. Do not add the terminating zero in any special way; adding it normally should leave the total unchanged.
Requirements: Use while, input(), and a running total.
Test: Enter 4, 7, -2, 0. The total should be 9.
'''

n = int(input("enter number: "))
total = 0

while n != 0:
    total += n
    n = int(input("enter number: "))

print(total)
