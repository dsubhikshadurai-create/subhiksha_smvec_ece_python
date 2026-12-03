a=input("Do you have hallticket:")
b=input("do u have id:")
c=int(input("Enter attendance percent:"))
if(a=="yes"):
    if(b=="yes"):
        if(c>=75):
            print("go to exam hall")
        else:
            print("ur attendance is low")
    else:
        print("get ur id")
else:
    print("Write in next sem")
