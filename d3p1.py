a=int(input("enter the amount:"))
d1=a-(a*0.05)
d2=a-(a*0.1)
d3=a-(a*0.2)
if(2000<a<5000):
    print("total:",d1)
elif(5000<a<10000):
    print("total:",d2)
elif(a>10000):
    print("total:",d3)
else:
    print("invalid",a)
