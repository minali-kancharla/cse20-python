students = ["Alex", "Maya", "John", "Sara"]

scores = [
    [85, 90, 95],
    [70, 80, 90],
    [100, 95, 85],
    [75, 85, 80]
]

'''
a. print(scores[1][1])
b. print(sum(scores[2]))
c. print(sum(scores[3]) / len(scores[3]))
d. score function
e. higehst score function

'''

def score(students, scores):
    for i in range(len(students)):
        total = sum(scores[i])
        print(students[i], total)
    return ""

print(score(students, scores))

def highest_score(students, scores):
    highest = 0
    for student_scores in scores:
        for score in student_scores:
            if score > highest:
                highest = score
        print(highest)
    return ""

print(highest_score(students, scores))