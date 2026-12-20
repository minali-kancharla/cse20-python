import math

scores = [85, 92, 78, 92, 95, 88, 88]
#popped_score = scores.pop()# Remove last item
scores.append(88)          # Add to end
#scores.remove(88)          # Remove specific value

print("Updated Scores List:", scores)
print("List Length:", len(scores))
print("Count of 92s:", scores.count(92))
print("Index of 95:", scores.index(95))
print("Sum of Scores:", sum(scores))
print("Average Score:", sum(scores) / len(scores))