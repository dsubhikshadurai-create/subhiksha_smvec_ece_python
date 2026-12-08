word="Python@123 Class"
alphabet=0
digits=0
space=0
symbol=0
for ch in word:
    if ch.isalpha():
      alphabet+=1
    elif ch.isdigit():
      digits+=1
    elif ch ==" ":
      space+=1
    else:
      symbol+=1
print("alphabet:",alphabet)
print("digits:",digits)
print("space:",space)
print("symbols:",symbol)
    
