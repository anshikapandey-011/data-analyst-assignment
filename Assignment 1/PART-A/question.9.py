# num1=int(input("enter a number1:"))
# num2=int(input("enter a number2:"))
# num3=int(input("enter a number3:"))
# if num1>num2:
#     print(num1,"all num are equals")
# elif num2>num3:
#     print(num2,"num2 is greater")
# elif num3>num1:
#     print(num3,"num3 is greater")
# else:
#     print("all are equals")


num1=int(input("enter a number1:"))
num2=int(input("enter a number2:"))
num3=int(input("enter a number3:"))
if num1==num2==num3:
    print("all numbers are equal")
elif num1==num2:
    print("num1 and num2 are equal.")
    if num1>num3:
        print("num1and num2 are greater")
    else:
        print("num3 is greater")
elif num2==num3:
    print("num2 and num3 are equal.")
    if num2>num1:
        print("num2 and num3 are greater.")
    else:
        print("num1 is greater.")
elif num1==num3:
    print("num1 and num3 are equal.")
    if num1>num2:
        print("num1 and num3 are equal")
    else:
        print("num2 is greater.")
else:
    print("all numbers are different.")
    if num1>num2 and num1>num3:
        print("num1 is greater.")
    elif num2>num3 and num2>num1:
        print("num2 is greater.")
    else:
        print("num3 is greater.")