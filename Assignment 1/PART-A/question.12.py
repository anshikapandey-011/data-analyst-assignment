salary=int(input("enter salary:"))
service=int(input("enter years:"))
if service>=5:
    bonus=salary*10/100
    final_salary = salary + bonus
    print("Bonus:", bonus)
    print("Final Salary:", final_salary)

else:
    bonus = 0
    final_salary = salary

    print("Bonus:", bonus)
    print("Final Salary:", final_salary)