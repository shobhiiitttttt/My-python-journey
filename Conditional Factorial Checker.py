n = int(input("Please tell me your number : "))
fact = 1
for i in range(1,n+1):
    fact = fact * i

print(f"Your factorial is {fact}")

n = int(input("Please tell your number : "))
even = 0
odd = 0
for i in range(1,n+1):
    if i % 2 == 0:
        even = even + i
    else:
        odd = odd + i
        
print(f"Youir sum of even and odd numbers are {even} and {odd} respectively")
        