def compare(S1, S2, n):
    if S1[:n] == S2[:n]:
        return True
    else:
        return False
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")
num = int(input("Enter number of characters to compare (n): "))
print("Result:", compare(str1, str2, num))
