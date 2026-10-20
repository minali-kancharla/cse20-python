# Find and print the longest word and its length.

words = ["python", "loop", "condition", "list", "function"]
longest = words[0]

for i in range(len(words)):
    if len(words[i]) > len(longest):
        longest = words[i]

print(f"longest: {longest}")
print(f"length: {len(longest)}")