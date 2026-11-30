num=int(input("enter a number:"))
for i in range(num):
    for j in range(num-i-1):
        print("a",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    print()