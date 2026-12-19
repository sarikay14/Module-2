import math

rows = int(input("Enter the number of rows: "))

for i in range(rows):
    print(" " * (rows - i - 1), end="")
    for j in range(i + 1):
        val = math.factorial(i) // (math.factorial(j) * math.factorial(i - j))
        print(val, end=" ")
    print()
