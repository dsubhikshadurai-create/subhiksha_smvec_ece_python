price=float(input("Enter price:"))
quantity=int(input("Enter quantity:"))
discount=float(input("Enter discount:"))
total=price*quantity
discamn=total/discount
final=total-discamn
print("total amount=",final)
