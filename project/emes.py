id = "1", "2", "3", "4", "5"
name = "Ram", "Shyam", "Hari", "Sita", "Hanuman"

fillID = input("ID : ")
fillName = input("Name : ")

check = False

for i in range(len(name)):
    if fillID == id[i] and fillName == name[i]:
        print("Login Successfull")
        check = True
        break
    else:
        print("Error")
        check = False
        break

if check == True:
    salary = int(input("Salary : "))

    rent = salary * 20 / 100
    travel = salary * 10 / 100 
    medical = salary * 5 / 100

    finalSalary = salary - rent - travel - medical

else:
    print("Error")

if salary < 30000:
    tax = salary * 0.01
elif salary <= 50000:
    tax = 300 + (salary - 30000) * 0.05
else:
    tax = 1300 + (salary - 50000) * 0.10

salaryTax = finalSalary - tax

print(
    "\n"
    "Salary Slip of",fillName,"\n"
    "Rent (20%):",rent,"\n"
    "Travel (10%):",travel,"\n"
    "Medical (5%):",medical,"\n"
    "\n"
    "Final Salary after allowance :",finalSalary,"\n"
    "\n"
    "Tax :",tax,"\n"
    "Net Salary :",salaryTax
    
)