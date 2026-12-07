# WPP to sum the series 1/1! + 4/2! + 27/3! + ... + nth term
def factorial(num):
    fact = 1
    for j in range(1, num + 1):
        fact = fact * j
    return fact
n = int(input("Enter the number of terms (n): "))
total_sum = 0
for i in range(1, n + 1):
    term = (i ** i) / factorial(i)
    total_sum = total_sum + term
print("Sum of the series up to", n, "terms is:", total_sum)
