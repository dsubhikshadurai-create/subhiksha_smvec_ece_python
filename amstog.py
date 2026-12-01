n=int(input("Enter value:"))
p=n
sum=0
while(n>0):
   d=n%10
   sum=sum+d*d*d
   n=n//10
if(p==sum):
    print("armstog num")
else:
    print("not armstog")
