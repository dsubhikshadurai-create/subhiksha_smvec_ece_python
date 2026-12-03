balance=int(input("Enter balance:"))
amt=int(input("Enter withdraw amount:"))
if(amt<=0):
    print("Withdrawal amount")
elif(amt % 100 !=0):
    print("multiple of 100")
elif(balance<amt):
    print("sufficient")
elif(balance-amt<1000):
     print("minimum")
else:
    balance=balance-amt
    print("withdrawal success")
    print("remaining balance:",balance)
    
