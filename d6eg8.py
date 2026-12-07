n=int(input("no of houses:"))
m=int(input("no of months:"))
for i in range(1,n+1):
    total=0
    print("house:",n)
    for j in range(1,m+1):
      con=int(input("Enter consumption:"))
      total=total+con
    print("total:",total)
