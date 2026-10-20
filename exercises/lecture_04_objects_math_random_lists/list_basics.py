import math

scores = [85, 92, 78, 92, 95, 88]
scores.append(90)          # Add to end
scores.remove(78)          # Remove specific value
popped_score = scores.pop()# Remove last item

print("Updated Scores List:", scores)
print("List Length:", len(scores))
print("Count of 92s:", scores.count(92))
print("Index of 95:", scores.index(95))
print("Sum of Scores:", sum(scores))
print("Average Score:", sum(scores) / len(scores))