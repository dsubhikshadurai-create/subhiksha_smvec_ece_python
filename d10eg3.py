a=int(input())
s1=set()
for i in range(a):
    student=int(input())
    s1.add(student)
b=int(input())
s2=set()
for i in range(b):
    student=int(input())
    s2.add(student)
s3=sorted(s1.symmetric_difference(s2))
print(s3)
