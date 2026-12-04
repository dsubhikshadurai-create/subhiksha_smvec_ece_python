a=int(input())
b=int(input())
for n in range(b,a-1,-1):
    temp=n
    rev=0
    while temp>0:
        rev=rev*10+temp%10
        temp//=10
    if n==rev:
        print(n)
        break
else:
        print("not")
