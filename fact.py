def fact_it(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

def fact_rec(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact_rec(n - 1)

num = int(input("Enter a number: "))
print("Without Recursion:")
print("Factorial =", fact_it(num))
print("With Recursion:")
print("Factorial =", fact_rec(num))
