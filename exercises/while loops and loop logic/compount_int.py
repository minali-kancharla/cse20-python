'''
An account starts with $500 and earns 4% compound interest annually. Use a while loop to determine how many whole years it takes for the balance to reach at least $1,000.
Print the number of years and the final balance.
Requirements: Calculate interest from the current balance each year and update the balance.
Challenge: Modify the program to ask the user for the starting balance, annual interest rate, and target balance.
'''

account = int(input("Current account balance: "))
interest = int(input("Annual interst rate: ")) * 0.01
target = int(input("Target balance: "))
years = 0

while account < target:
    account = account * (1 + interest)
    years += 1

print(f"it takes {years} years for your account balance to reach ${target:.2f}")
print(f"Final balance: ${account:.2f}")