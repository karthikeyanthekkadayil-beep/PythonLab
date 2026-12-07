# WPP using functions to implement formulae for permutations and combinations
def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    return fact
def permutation(n, r):
    return factorial(n) // factorial(n - r)
def combination(n, r):
    return factorial(n) // (factorial(r) * factorial(n - r))
n = int(input("Enter the value of n: "))
r = int(input("Enter the value of r: "))
if n < 0 or r < 0 or r > n:
    print("Invalid input! Ensure that n >= r >= 0.")
else:
    print("Permutations P(", n, ",", r, ") =", permutation(n, r))
    print("Combinations C(", n, ",", r, ") =", combination(n, r))
