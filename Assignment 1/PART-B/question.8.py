# num=int(input("enter a number:"))
# for i in range(num):
#     for j in range(num-i):
#         print(" ",end=" ")
       
#     for k in range(2*i+1):
#         print("*",end=" ")
        
#     print()
# for i in range(num-1):
#     for j in range(i+1):
#         print(" ",end=" ")
       
#     for k in range(2*(num-i-1)-1):
#         print("*",end=" ")
        
#     print()
num = int(input("Enter a number: "))

# Upper Pyramid
for i in range(num):
    for j in range(num-i-1):
        print(" ", end=" ")

    for k in range(2*i+1):
        print("*", end=" ")

    print()

# Lower Inverted Pyramid
for i in range(num-1):
    for j in range(i+1):
        print(" ", end=" ")

    for k in range(2*(num-i-1)-1):
        print("*", end=" ")

    print()