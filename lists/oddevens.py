import random

def get_evens(numbers):
    evens = []
    for item in numbers:
        if item % 2 == 0:
            evens.append(item)
    return evens

def get_odds(numbers):
    odds = []
    for i in numbers:
        if i % 2 == 1:
            odds.append(i)
    return odds

n = int(input())
numbers = []
for i in range(n):
    value = random.randint(0,100)
    numbers.append(value)
print("List values: ", numbers)
evens = get_evens(numbers)
odds = get_odds(numbers)

print("Evens: " , evens, " Length: ", len(evens))
print("Odds: ", odds, "Length: ", len(odds))