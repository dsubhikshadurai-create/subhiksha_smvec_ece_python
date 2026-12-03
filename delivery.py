amount=int(input("Enter total amount:"))
premium=input("Are u premium member:")
if(amount>=999 or premium=="yes"):
    print("free delivery")
else:
    print("no free delivery")
