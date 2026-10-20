text = "Python Programming"

print("--- Indexing ---")
print("First character (index 0):", text[0])
print("Last character (index -1):", text[-1])

substring = text[0:6]  # Extracts "Python"
print("Substring [0:6]:", substring)

reversed_text = text[::-1]
print("Reversed string:", reversed_text)

length = len(text)
print("Length of string:", length)

greeting = "Hello, " + text + "!"
print("Concatenated string:", greeting)


def check_palindrome(phrase):
    # Clean string: lowercase and remove spaces
    cleaned = "".join(phrase.lower().split())
    is_pal = (cleaned == cleaned[::-1])
    return is_pal

test_word = "Racecar"
print(f"Is '{test_word}' a palindrome? {check_palindrome(test_word)}")

test_phrase = "A man a plan a canal Panama"
print(f"Is '{test_phrase}' a palindrome? {check_palindrome(test_phrase)}")