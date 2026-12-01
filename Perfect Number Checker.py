n = int(input("Check if number is a perfect or not : "))
perf = 0
for i in range(1,n):
    if n%i == 0:
        perf = perf + i
        
if perf == n:
    print("Yes, the number you have entered is a perfect number.")
else:
    print("No, the number you have entered is not a perfect number.")