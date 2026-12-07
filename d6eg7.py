n=int(input("Food item:"))
total=0
for i in range(1,n+1):
    price=int(input("Enter the price:"))
    quantity=int(input("Enter the quantity:"))
    bill=price*quantity
    total+=bill
print("Total bill:",total)
