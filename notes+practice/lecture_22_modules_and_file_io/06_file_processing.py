filename = input("Enter a filename: ")

with open(filename, "r") as file:
    lines = file.readlines()

num_lines = len(lines)

num_characters = sum(len(line) for line in lines)

num_words = sum(len(line.split()) for line in lines)

print("Number of lines:", num_lines)
print("Number of characters:", num_characters)
print("Number of words:", num_words)
