s = "the cat saw the dog and the bird"

w = s.split()
print(len(w))
print(len(set(w)))

unique_words = []

for word in w:
    if word not in unique_words:
        unique_words.append(word)

print(unique_words)