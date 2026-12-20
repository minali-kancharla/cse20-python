def make_email(first, last, year):
    f = str(first).lower()
    l = str(last).lower()
    y = str(year)
    if 1900 < int(y) < 2099:
        return f"{f[0]}.{l}{y[-2:]}@ucsc.edu"
    else:
        return "Error"

print(make_email("Minali", "kancharla", 2008))