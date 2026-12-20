def exception(x, y):
    try:
        return x/y
    except ZeroDivisionError:
        return "Cannot divide by zero."
    finally: "done"


print(exception(10, 0))
print(exception(10, 2))