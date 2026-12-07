# Write lambda functions to find the area of square, rectangle and triangle
area_square = lambda side: side ** 2
area_rectangle = lambda length, width: length * width
area_triangle = lambda base, height: 0.5 * base * height
s = float(input("Enter side of square: "))
print("Area of square:", area_square(s))
l = float(input("Enter length of rectangle: "))
w = float(input("Enter width of rectangle: "))
print("Area of rectangle:", area_rectangle(l, w))
b = float(input("Enter base of triangle: "))
h = float(input("Enter height of triangle: "))
print("Area of triangle:", area_triangle(b, h))
