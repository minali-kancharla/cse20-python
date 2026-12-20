
def count_vowels(text):
    count = 0
    for char in text:
        if char in "aeiouAEIOU":
            count += 1
    return count

print(count_vowels("Applied Mathematics")) 
print(count_vowels("UCSC"))
print(count_vowels(""))