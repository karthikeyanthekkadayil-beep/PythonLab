class Bankaccount:
	def __init__(self):
		self.name=""
		self.accountno=0.0
		self.accounttype=""
		self.accountbalance=""
	def assign_val(self,n,accno,acct,accb):
		self.name=n
		self.accountno=accno
		self.accounttype=acct
		self.accountbalance=accb
	def deposit(self,amt):
		if amt<=0:
			print ("Invalid Input..!")
		else:
			self.accountbalance=self.accountbalance+amt
			print (amt,"Deposit current balance",self.accountbalance)
	def withdraw(self,wamt):
		if wamt<=0:
			print("Invalid Input...")
		elif self.accountbalance<wamt:
			print("Sorry not enough balance")
		else:
			self.accountbalance-=wamt
			print ("Balance Amount",self.accountbalance)
	def display(self):
		print ("Name                :",self.name)
		print ("Account NO          :",self.accountno)
		print ("Account Type        :",self.accounttype)
		print ("Account Balance     :",self.accountbalance)
ac=Bankaccount()
ac.assign_val(input("Name :"),input("Account No :"),input("Account Type :"),float(input("Account balance")))
while True:
	print("\n1. Deposit\n2.Withdraw\n3.Display\n4.Exit\n Enter your choice")
	a=int(input())
	match a:
		case 1:ac.deposit(float(input("enter the amount")))
		case 2:ac.withdraw(float(input("enter the amount")))
		case 3:ac.display()
		case 4:print ("EXITING");break
		case _:print ("INVALID INPUTS")
