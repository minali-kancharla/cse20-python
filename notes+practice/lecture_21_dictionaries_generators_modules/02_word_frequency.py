def count_words(sentence):
    count = {}
    for word in sentence.split():
        if word in count:
            count[word] += 1
        else:
            count[word] = 1
    return count

sentence = "apple banana apple orange banana apple"  
print(count_words(sentence))