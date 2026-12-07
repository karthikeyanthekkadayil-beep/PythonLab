#WPP to implement a menu-driven calculator. Use separate functions for the different
def add(a,b):
	return a+b
def sub(a,b):
	return a-b
def mult(a,b):
	return a*b
def div(a,b):
	return a/b
a=0
while True:
	print("-----ENTER THE CHOICE-----")
	print("1.ADDITION\n2.SUBSTRATION\n3.MULTIPLICATION\n4.DIVISION\n5.EXIT")
	a=int(input("ENTER YOUR CHOICE :"))
	if(a!=5):
		n1=int(input("ENTER NUMBER 1:"))
		n2=int(input("ENTER NUMBER 2:"))
	match a:
		case 1:print("RESULT =",add(n1,n2))
		case 2:print("RESULT =",sub(n1,n2))
		case 3:print("RESULT =",mult(n1,n2))
		case 4:print("RESULT =",div(n1,n2))
		case 5:print("EXITING");exit(1)
		case _:print("INVALID INPUT")
