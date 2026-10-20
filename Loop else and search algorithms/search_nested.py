matrix = [
    [200, 22, 2],
    [700, 34, 95],
    [45, 46, 89]
]

x = int(input(": "))
if x in matrix:
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            if matrix[r][c] == target:
                print(r, c)
                break
            else:
                continue
            break
        else:
            print("Not found")
else:
    print("entered value not found in ")