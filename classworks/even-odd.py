import random
def get_evens(numbers):
    evens = []
    for a in numbers:
        if a % 2 == 0:
            evens.append(a)
    return evens

def get_odds(numbers):
    odds = []
    for a in numbers:
        if a % 2 == 1:
            odds.append(a)
    return odds

n = int(input())
numbers = []
for i in range(n):
    a = random.randint(0,100)
    numbers.append(a)
print(numbers)
evens = get_evens(numbers)
odds = get_odds(numbers)

print("Evens:", evens, ", number of evens: ", len(evens))
print("Odds:", odds, ", number of odds:", len(odds))
