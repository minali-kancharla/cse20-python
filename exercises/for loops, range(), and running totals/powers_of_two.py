# Print the first 10 powers of two, starting with \(2^0\) and ending with \(2^9\).

n = int(input())

for i in range(1, 11):
    print(f"{n}^{i} = {n**i}")
