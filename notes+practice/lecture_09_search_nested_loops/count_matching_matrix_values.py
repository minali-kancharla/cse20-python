# Count how many times 1 appears in the matrix.

matrix = [
    [1, 2, 1],
    [3, 1, 4],
    [1, 5, 6]
]

count = 0
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == 1:
            count += 1
            
print(count)
