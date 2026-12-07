n=int(input("Enter no of students:"))
m=int(input("Enter no of subjects:"))
for i in range(1,n+1):
    total=0
    print("Student:",i)
    for j in range(1,m+1):
        mark=int(input("Enter mark:"))
        total=total+mark
    avg=total/m
    print("Total mark:",total)
    print("average:",avg)
