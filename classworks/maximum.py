import random
n = int(input())
numbers = []
for i in range(n):
    a = random.randint(0,100)
    numbers.append(a)



numbers.sort()
numbers.reverse()

print(numbers)
#print(max(numbers))
mx = numbers[0]
for a in numbers:
    if a>mx:
        mx = a

print("Max  = ", mx)
print("Max index = ", numbers.index(mx))
