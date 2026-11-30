principal=float(input("enter principal:"))
rate=float(input("enter rate:"))
time=float(input("enter time in years:"))
simple_interest =(principal*rate*time)/100
total_amount=principal+simple_interest
print("Principal:", principal)
print("Rate:", rate, "%")
print("Time:", time, "years")
print("Simple Interest:", simple_interest)
print("Total Amount:", total_amount)

