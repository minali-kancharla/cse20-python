# Given the string "Santa Cruz", find and print the index of the first vowel.

a = "santa cruz"

for i in range(len(a)):
    if a[i] in "aeiou":
        print(i)