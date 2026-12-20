# 1. SYNTAX ERROR
#   def greet(name)
#       print("Hello", name)

def greet_fixed(name):
    print("Hello", name)

# 2. INDENTATION ERROR
#   def check_score(score):
#       if score >= 50:
#       print("Passed")

def check_score_fixed(score):
    if score >= 50:
        print("Passed")

# 3. SEMANTIC / LOGICAL ERROR
#   def average_buggy(a, b):
#       return a + b / 2

def average_buggy(a, b):
    return a + b / 2


def average_fixed(a, b):
    return (a + b) / 2

# 4. RUNTIME ERROR
#   def divide_items_buggy(total, count):
#       return total / count
#   # Calling divide_items_buggy(10, 0) raises ZeroDivisionError at runtime.

def divide_items_buggy(total, count):
    return total / count


def divide_items_fixed(total, count):
    if count == 0:
        return None
    return total / count