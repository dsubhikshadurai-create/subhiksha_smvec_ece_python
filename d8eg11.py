marks=[
    [70,80,90],
    [85,75,80],
    [90,95,85]
    ]
highest=0
for i in range(len(marks)):
    total=sum(marks[i])
    if total>highest:
        highest=total
        row=i+1
print("Row:",row)
print("Total:",highest)
