# reversing a string without using in build tools
n =input("Please enter your name : ")
a = n
b = ""

for i in range(len(a)-1,-1,-1):
    b = b + a[i]
    
if b == a:
    print("Your name is a pallindrome")
else:
    print("No, Its not a pallindrome")