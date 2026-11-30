year=int(input("enter year:"))
if year%400==0:
    print(year,"is leap year.")
elif year%4==0:
    print(year,"is leap year.")
elif year%100==0:
    print(year,"is not leap year.")
else:
    print(year," not leap year")
