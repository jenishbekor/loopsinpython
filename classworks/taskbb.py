import random
n = int(input())
numbers = []
for i in range(n):
    a = random.randint(0,100)
    numbers.append(a)

print(numbers)

sum = 0
for a in numbers:
    sum = sum + a

print("Sum=",sum)

avg = sum / n
print("Average = ",avg)

for a in numbers:
    if a>avg:
        print(a, end=' ')
