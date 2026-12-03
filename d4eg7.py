a=int(input("Enter temp:"))
if(a<18):
    print("Turn on heater")
elif(18<=a<=25):
    print("comfortable temp")
elif(26<=a<=35):
    print("turn on cooling")
else:
    print("Critical temp alert")
