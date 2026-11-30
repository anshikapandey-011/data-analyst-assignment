num=int(input("enter a number:"))
count=1
for i in range(1, num+1):
    for j in range(i):
        print(count,end="")
        count+=1
    print( )