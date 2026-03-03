global balance
balance=15000
global IFSC
IFSC="BK001438"
def deposit(b,deposit):
    dep=balance+deposit
    
    print("Updated Balance:",dep)
    return dep

def withdraw(d,withdraw):
    dep = balance+d
    wid=dep-withdraw
    print("Updated Balance:",wid)
    return wid

def getbal():
    print("The Current Balance is: ",balance)
    return balance

def accInfo(name,accno):
    print("Acount Holder name:",name)
    print("Account number:",accno)
    print("IFCS Code:",IFSC)
    return name,accno

    
def greet(name):
    print("Thanks ",name)



