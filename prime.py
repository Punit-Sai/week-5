def prime_it(n):
    count = 0
    for i in range(1, n):
        if n % i == 0:
            count += 1
    return count

def prime_rec(n, i=2, count=0):
    if i > n:
        return count
    if n % i == 0:
        count += 1
    return prime_rec(n, i + 1, count)

num = int(input("Enter a number: "))
print("Without Recursion:")
c1 = prime_it(num)
if c1 == 1:
    print("Prime Number")
else:
    print("Not a Prime Number")

print("With Recursion:")
c2 = prime_rec(num)
if c2 == 1:
    print("Prime Number")
else:
    print("Not a Prime Number")
