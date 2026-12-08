x = input("Please enter anything you want to calculate with : ")
a = x

alpha = 0
num = 0
char = 0

for i in a:
    if i.isalpha():
        alpha += 1
    elif i.isdigit():
        num += 1
    else:
        char += 1
    
print(f"Your total numbers of alphabets are {alpha}\nYour total numbers of digits are {num}\nYour total numbers of special charecters are {char}")