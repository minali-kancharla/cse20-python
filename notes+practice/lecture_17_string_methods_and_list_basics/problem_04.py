s = "Python is FUN"

print(s.find("python")) # - 1, not found
print(s.lower().find("python")) # 0
print(s.replace("FUN", "interesting")) # "Python is interesting"
print(s.startswith("Py")) # True
print(s.endswith("fun")) # False