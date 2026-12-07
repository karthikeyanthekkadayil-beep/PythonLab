# WPP to print the nth prime number [Use function to check whether a number is prime or not]
def prime(n):
    if n < 2:
        return 1
    i = 2
    p = 0
    while i <= n**0.5:
        if n % i == 0:
            p = 1
            break
        i = i + 1
    return p

a = int(input("Enter the value of n: "))
j = 2
c = 0

while c < a:
    if prime(j) == 0:
        c = c + 1
    j = j + 1

print(j - 1, "is the", a, "th prime")

