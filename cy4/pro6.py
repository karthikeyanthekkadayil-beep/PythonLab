# WPP to display first n multiples of 3 using anonymous function
terms = int(input("Enter the number of terms: "))
multiples = list(map(lambda x: 3 * x, range(1, terms + 1)))
print("First", terms, "multiples of 3 are:", multiples)
