university = "UCSC"
unit = 5

def show_names():
    major = "Applied Mathematics"
    year = 1
    print(locals())
    
print(globals().get("university"))
print(globals().get("unit"))

show_names()