# Search for 46 in the following nested list and print its row and column indices.
matrix = [
    [200, 22, 2],
    [700, 34, 95],
    [45, 46, 89]
]

x = int(input(": "))
if x in matrix:
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == x:
                print("Row:", i)
                print("Column:", j)
                break
else:
    print("entered value not found in ")