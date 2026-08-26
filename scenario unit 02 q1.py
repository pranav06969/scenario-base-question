
memo = {}

def fibonacci(n):
    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fibonacci(n - 1) + fibonacci(n - 2)
    return memo[n]



N = int(input("Enter the number of Fibonacci numbers: "))


print("Fibonacci Sequence:")

for i in range(N):
    print(fibonacci(i), end=" ")