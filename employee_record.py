id = int(input("Enetr the ID of the employee =  "))
name = input("Enter the name of employee = ")
b_salary = int(input("Enetr the employee salary = "))

da = b_salary*0.05
hra = b_salary*0.12
ta = b_salary*0.08
g_salary = b_salary+da+hra+ta
itax = b_salary*0.10
net_salary = g_salary - itax

print("\n*----EMPLOYEE DETAILS-----*")
print("Employee name = ",name)
print("employee Id = ",id)
print("employee basic salary = ",b_salary)
print("The da = ",da)
print("the hra = ",hra)
print("the ta = ",ta)
print("the gross salary = ",g_salary)
print("the Itax = ",itax)
print("the net salary = ",net_salary)