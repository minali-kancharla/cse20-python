''' Ask for a person's age and whether they have a ticket (yes or no).
- If age is at least 18, check whether they have a ticket.
- If they have a ticket, print "Entry allowed".
- If they do not, print "Ticket required".
- If they are under 18, print "Age requirement not met".
'''

age = int(input("Age: "))
tix = input("do you have a ticket? (y/n): ")

if age >= 18:
    if tix == "y":
        print("entry allowed")
    else:
        print("ticket required")
else:
    print("age requirement not met")