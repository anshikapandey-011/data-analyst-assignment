num = int(input("Enter number:"))
size = 2*num-1

for i in range(size):
    for j in range(size):
        if i == 0 or j == 0 or i == size-1 or j == size-1:
            print(num, end=" ")
        else:
            print(num-1,end=" ")
    print()