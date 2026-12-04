import random
n = int(input())
numbers = []
for i in range(n):
    val = random.randint(0, 100)
    numbers.append(val)
print("Values: ", numbers)
sum = 0
for item in numbers:
    sum += item
average = sum / n
print("Average = ", average)

greater = []
for item in numbers:
    if item > average:
        greater.append(item)

print("Values greater than average: ", greater)
