#WPP to print the Fibonacci series using recursion.
def  fibo(a,b,n):
	if(a>=n):
		return
	else:
		print(a)
		c=a+b
		fibo(b,c,n)
num=int(input("enter the limit"))
fibo(0,1,num)
