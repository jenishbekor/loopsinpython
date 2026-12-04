
numbers = list(map(int,input().split()))

# we need only values, if we want to get only value
for item in numbers:
    item = -1

print(numbers)

# we need index and values, we want to change some value
for i in range(len(numbers)):
    numbers[i] = -1
print(numbers)