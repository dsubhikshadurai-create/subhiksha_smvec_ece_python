n=str(input())
vowels=0
consonents=0
for i in n:
    if i in "aeiouAEIOU":
        vowels+=1
    else:
        consonents+=1
print("vowels:",vowels)
print("consonents:",consonents)
