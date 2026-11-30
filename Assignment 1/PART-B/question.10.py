num=int(input("enter a number:"))
for i in range(num):
    for j in range(num-i-1):
        print(" ",end=" ")
    for k in range(2*i+1):
        if k==0 or k==2*i or i== num-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")

    print( )