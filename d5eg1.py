n=int(input())
frequency=[0]*10
if n==0:
    frequency[0]=1
while n>0:
    digit=n%10
    frequency[digit]+=1
    n//=10
for digit in range(10):
    if frequency[digit]>0:
        print(digit,":",frequency[digit])
