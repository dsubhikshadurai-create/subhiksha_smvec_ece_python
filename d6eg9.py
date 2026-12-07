n=int(input("enter product:"))
m=int(input("Enter quantities:"))
for i in range(1,n+1):
    total=0
    print("Product:",i)
    for j in range(1,m+1):
        sales=int(input("Enter salles quantity:"))
        total=total+sales
    print("Total:",total)
