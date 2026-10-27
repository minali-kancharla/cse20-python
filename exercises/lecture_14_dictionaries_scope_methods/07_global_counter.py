login_count = 0

def record_login():
    global login_count # tells Python that record_login() should modify the global variable instead of creating a local variable
    login_count += 1
    return login_count

def get_login_count():
    return login_count # does not need global because it only reads the variable and does not modify it

print(record_login())
print(record_login())
print(record_login())
print(record_login())
print(record_login())

print(get_login_count())