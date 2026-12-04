n=int(input())
a=list(map(int,input().split()))
target=int(input())
for i in range(n):
    if a[i]==target:
        print(i)
        break
else:
    print("not found")
