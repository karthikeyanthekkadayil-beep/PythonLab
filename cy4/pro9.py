# WPP to add variable length integer arguments passed to the function. [Also demo the use of docstrings]
def add_numbers(*args):
	total = 0
	for num in args:
		total = total + num
	return total
print("Docstring of add_numbers:")
print(add_numbers.__doc__)
print("Sum of 2 numbers (10, 20):", add_numbers(10, 20))
print("Sum of 4 numbers (5, 15, 25, 35):", add_numbers(5, 15, 25, 35))
print("Sum of 0 numbers:", add_numbers())
