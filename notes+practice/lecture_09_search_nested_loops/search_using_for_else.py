# Search a list for a target. Print "Found" and use break when the target exists. Use the loop's else to print "Not found" if the loop completes without finding it.
# Test both a present and absent target.
# Requirement: The else must align with the for, not the if.

a = [4, 24, 3, 4, 1, 4, 6, 6, 36, 63, 6, 8]
x = int(input(": "))
for i in range(len(a)):
    if a[i] == x:
        print("found")
        break
else:
    print("not found")