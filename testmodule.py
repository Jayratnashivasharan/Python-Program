import BankModule

name=input("Enter Account Holder Name:")
accno=input("Enter Your Acc Number:")
BankModule.accInfo(name,accno)

b=BankModule.getbal()

d=int(input("Enter deposite amount:"))
print(BankModule.deposit(b,d))

'''x=d+b
w=int(input("Enter Withdraw amount:"))
print(x)
print(BankModule.withdraw(x,w))
'''
w=int(input("Enter Withdraw amount:"))
print(BankModule.withdraw(d,w))

j=BankModule.greet(name)


