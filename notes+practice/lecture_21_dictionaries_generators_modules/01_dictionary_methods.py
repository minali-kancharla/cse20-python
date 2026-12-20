scores = {
    "Maya": 85,
    "Alex": 92,
    "Jordan": 78
}

print("STUDENT'S NAMES")    
for key in scores.keys():
    print(key)

print("STUDENT'S SCORES")
for value in scores.values():
    print(value)

print("STUDENT'S NAMES AND SCORE")
for key, value in scores.items():
    print(f"{key}: {value}")