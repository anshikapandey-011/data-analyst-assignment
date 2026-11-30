num=int (input("enter a number:"))
reverse=0
while num>0:
    digit=num%10
    reverse=reverse*10+digit
    num=num//10
print("reverse",reverse)

 
# num=input("enter a number:")
# reverse=""
# for i in num:
#     reverse=i+reverse
#     print(num,"is reverse",reverse)

# num = input("Enter number: ")
# reverse = num[::-1]

# print("Reverse:", reverse)