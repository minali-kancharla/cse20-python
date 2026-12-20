def clean_list(words):
    words.remove("bad")
    words.pop()
    words[0] = "good"
    return words

print(clean_list(["bad", "hello", "world", "Python"]))