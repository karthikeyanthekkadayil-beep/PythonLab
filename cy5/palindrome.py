def is_palindrome(s):
    """Return True if s reads the same forwards and backwards."""
    return s == s[::-1]


if __name__ == "__main__":
    text = input("Enter a string: ")
    if is_palindrome(text):
        print(text, "is a palindrome")
    else:
        print(text, "is not a palindrome")
