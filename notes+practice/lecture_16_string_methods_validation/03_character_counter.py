def char_types(text):
    upper = 0
    lower = 0
    digit = 0
    other_characters = 0
    for i in text:
        if i.isalpha():
            if i.isupper():
                upper += 1
            elif i.islower():
                lower += 1
        elif i.isdigit():
            digit += 1
        else:
            other_characters += 1

    print("Uppercase:", upper)
    print("Lowercase:", lower)
    print("Digits:", digit)
    print("Other characters:", other_characters)


char_types("Go Banana 2026!")