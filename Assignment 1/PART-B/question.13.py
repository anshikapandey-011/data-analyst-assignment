num = int(input("Enter a number: "))

for i in range(num):
    for j in range(num-i):
        print(j+1, end="")
    print()

# num = int(input("Enter a number: "))

# for i in range(1,num+1):
#     for j in range(num-i):
#         print(i, end="")
#     print()