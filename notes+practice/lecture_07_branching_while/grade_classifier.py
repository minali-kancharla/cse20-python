''' Ask for a score from 0 to 100 and print its letter grade using these thresholds:
- A: 90–100
- B: 80–89
- C: 70–79
- D: 60–69
- F: below 60
Reject scores outside 0–100.
Challenge: Why must you check for an A before checking for a B?
'''

x = int(input("Score (0-100): "))

if 90 <= x <= 100:
    print("A")
elif 80 <= x <= 89:
    print("B")
elif 70 <= x <= 79:
    print("C")
elif 60 <= x <= 69:
    print("D")
elif 0 <= x <= 59:
    print("F")
else:
    print("score is outside range")