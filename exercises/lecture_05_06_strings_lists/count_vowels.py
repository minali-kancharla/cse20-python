# Ask for a string and count the total vowels in it. Treat uppercase and lowercase vowels equally.

s = input(": ")
count = 0 

for i in range(len(s)):
    if s[i] in "AEIOUaeiou":
        count += 1

print(f"number of vowels: {count}")