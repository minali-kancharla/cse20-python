def build_word_index(words):
    index_map = {}
    for idx, word in enumerate(words):
        if word not in index_map:
            index_map[word] = []
        index_map[word].append(idx)
    return index_map


def search_word(index_map, target):
    return index_map.get(target, [])


words = ["apple", "banana", "apple", "orange", "banana", "apple"]
word_index = build_word_index(words)

print("Index dictionary:", word_index)
print("Positions of 'apple': ", search_word(word_index, "apple"))
print("Positions of 'banana':", search_word(word_index, "banana"))
print("Positions of 'grape': ", search_word(word_index, "grape"))