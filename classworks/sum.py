
# n = 12 // divisors: 1, 2, 3, 4, 6, 12
# divisors(12) -> 6
def divisors(n):
    count = 0
    for i in range(1, n+1):
        if n % i == 0:
            print(i, end=' ')
            count = count + 1

def is_prime(n):
    count = 0
    for i in range(1, n+1):
        if n % i == 0:
            count = count + 1
    if count == 2:
        return True
    return False

# how to use function
# lets find all prime numbers between 1 and 100

divisors(12)

a = int(input())
b = int(input())
for i in range(a, b+1):
    if is_prime(i):
        print(i, end=' ')













