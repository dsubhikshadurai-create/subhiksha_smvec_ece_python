n= int(input())
for i in range(1,n+1):
    total=0
    print("Employee",i)
    for j in range(1,6):
        hours=int(input("Enter hours:"))
        total=total+hours
    print("total working hours:",total)
