
def fib_it(n):
    a, b = 0, 1
    print("Fibonacci Series using Iteration:")
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

def fib_rec(n):
    if n <= 1:
        return n
    else:
        return fib_rec(n-1) + fib_rec(n-2)

num = int(input("Enter number of terms: "))
fib_it(num)

print("\nFibonacci Series using Recursion:")
for i in range(num):
    print(fib_rec(i), end=" ")
