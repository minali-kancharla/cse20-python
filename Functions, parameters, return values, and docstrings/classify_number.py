# Write classify_number(number) that returns "positive", "negative", or "zero".

def classify_number(number):
    '''
    purpose: classifies argument as either postive, negative, or zero
    parameter: number
    return value: postive, negative, or zero
    '''
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"

print(classify_number(3)) # positive
print(classify_number(-3)) # negative
print(classify_number(0)) # zero