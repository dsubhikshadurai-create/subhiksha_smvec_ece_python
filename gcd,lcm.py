
a=int(input("Enter 1st num:"))
b=int(input("Enter 2nd num:"))
x=abs(a)
y=abs(b)
while y!=0:
    x,y=y,x%y
gcd=x
if a==0 or b==0:
    lcm=0
else:
    lcm=abs(a*b)//gcd
print(gcd)
print(lcm)
