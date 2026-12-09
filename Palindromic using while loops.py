#  while loops

a = int(input("Plesse enter your number : "))
copy = a
rev = 0

while a > 0:
    rev = (rev * 10 + a % 10)
    a = a//10

if copy == rev:
    print(f"Yes, the number {copy} you have entered is a palindromic number")
else:
    print(f"No, the number {copy} you have entered is not a palindromic number")
