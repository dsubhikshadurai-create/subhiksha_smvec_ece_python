a=[-10,20,0,-5,30,-15,0,8]
positive=[]
negative=[]
zero=[]
for i in a:
     if i>0:
         positive.append(i)
     elif i<0:
         negative.append(i)
     else:
         zero.append(i)
print("positive:",positive)
print("Negative:",negative)
print("Zero:",zero)
