def text_processing(text):
    text = text.lower().split()
    list_of_words = []
    for word in text:
        list_of_words.append(word)
    total_words = len(list_of_words)
    word_count = {}
    for word in list_of_words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    return list_of_words, word_count

text = "Starting a morning routine with a short walk outside can steady your energy before the workday even begins. Daylight signals your brain to dial back melatonin, while a few minutes of brisk movement warms your joints and clears mental fog."

print(text_processing(text))