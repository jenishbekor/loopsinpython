matrix = [
    [1, 2, 3],
    [10, 20, 30],
    [100, 200, 300]
]

for row in matrix:
    for num in row:
        print(f"{num:4}", end="")
    print() # Move to the next row