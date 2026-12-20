user_sentence = input("Enter a sentence: ")

# .strip() to remove leading/trailing whitespace
cleaned_sentence = user_sentence.strip()
print(f"\nCleaned sentence: '{cleaned_sentence}'")

print("Uppercase:", cleaned_sentence.upper())
print("Lowercase:", cleaned_sentence.lower())

# .count() to find occurrences of a specific character or substring
search_char = "e"
print(f"The character '{search_char}' appears {cleaned_sentence.count(search_char)} times.")

# 5. .replace() to substitute words or characters
replaced_sentence = cleaned_sentence.replace("Python", "Coding")
print("Replaced sentence:", replaced_sentence)

# 6. .startswith() and .endswith() checks
print("Starts with 'Hello':", cleaned_sentence.startswith("Hello"))
print("Ends with '.':", cleaned_sentence.endswith("."))

words_list = cleaned_sentence.split()
total_words = len(words_list)
print(f"\nNumber of words: {total_words}")

vowels = "aeiou"
vowel_count = 0

for char in cleaned_sentence.lower():  # Convert to lowercase for uniform comparison
    if char in vowels:
        vowel_count += 1

print(f"Total vowel count: {vowel_count}")


my_string = "hello"
print(f"Original string: {my_string}")
