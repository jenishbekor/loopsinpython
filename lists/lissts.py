import random

def print2D(matrix):
    for row in matrix:
        for item in row:
            print(f'{item:4}', end='')
        print()

rows = int(input())
cols = int(input())

matrix = [ [0]*cols for i in range(rows) ]

count = 1

for j in range(cols):
    for i in range(rows):
        matrix[i][j] = count #random.randint(1, 100) #int( input() )
        count += 1

print2D(matrix)


