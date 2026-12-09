a=[10,20,30,40,20]
b=[30,40,50,60,30]
c=[]
for i in a:
    if i in b:
        c.append(i)
print(c)
