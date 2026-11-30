num=int(input("enter a number:"))
for i in range(num):
    for j in range(i):
        print(" ",end=" ")
       
    for k in range(2*num-2*i-1):
        print("*",end=" ")
        
    print()