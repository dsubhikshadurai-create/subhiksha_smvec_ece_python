n=int(input())
emails=set()
for i in range(n):
    email=input()
    emails.add(email)
print("Unique Emails:",len(emails))
