a = int(input())
b = int(input())
for i in range(a, b+1, 1):
    if i%2==0:
        print(i, end=' ')

# even numbers from a to b
# a=5, b=15 => 6 8 10 12 14
# a=6, b=15 => 6 8 10 12 14