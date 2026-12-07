from palindrome import is_palindrome


def longest_palindromic_substring(s):
    longest = ""
    n = len(s)
    for i in range(n):
        for j in range(i + 1, n + 1):
            sub = s[i:j]
            if is_palindrome(sub) and len(sub) > len(longest):
                longest = sub
    return longest


text = input("Enter a string: ")
print("Longest palindromic substring:", longest_palindromic_substring(text))
