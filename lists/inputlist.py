import random
n = int( input() )
numbers = []
for i in range(n):
    val = random.randint(0,100)  #int(input())
    numbers.append(val)
print(numbers)

