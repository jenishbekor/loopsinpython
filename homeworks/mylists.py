import random

numbers = list(map(int, input("Enter numbers: ").split()))

numbers = []
for i in range(10):
    random_val = random.randint(1,100)
    numbers.append(random_val)
print("Values:", numbers)
sum = 0
for value in numbers:
    sum = sum + value
avg = sum / len(numbers)
print("sum = ",sum)
print("average = ", avg)

for value in numbers:
    if value > avg:
        print(value)
