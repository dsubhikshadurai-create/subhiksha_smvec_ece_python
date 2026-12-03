m1=int(input("enter m1:"))
m2=int(input("enter m2:"))
m3=int(input("enter m3:"))
m4=int(input("enter m4:"))
m5=int(input("enter m5:"))
total=m1+m2+m3+m4+m5
av=(m1+m2+m3+m4+m5)/5
if(90<=av<=100):
    print("grade a")
elif(80<=av<=89):
    print("grade b")
elif(70<=av<=79):
    print("grade c")
elif(60<=av<=69):
    print("grade d")
elif(50<=av<=59):
    print("grade e")
else:
    print("fail")
