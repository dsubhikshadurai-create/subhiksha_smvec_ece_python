amount=int(input("Enter total amount:"))
if(amount>=2000 and amount<=5000):
    discount=5
elif(amount>=5000 and amount<=10000):
    discount=10
elif(amount>=10000):
    discount=20
else:
    print("no discount")
final_bill= amount-(amount*discount/100)
print("final bill:",final_bill)
