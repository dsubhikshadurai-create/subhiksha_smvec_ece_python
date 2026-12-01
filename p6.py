a=int(input("enter a value:"))
b=int(input("enter b value:"))
x=a
y=b
while y!=0:
    r=x%y
    x=y
    y=r
print(x==1)

    

