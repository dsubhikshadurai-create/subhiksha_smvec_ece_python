pin="1234"
a=input("Enter pin:")
if(len(a)==4):
    if(a==pin):
        print("Access granted")
    else:
        print("Incorrect pin")
else:
    print("invalid pin format")
           
