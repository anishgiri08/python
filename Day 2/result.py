name = input("Student's Name : ")
eng = int(input("Enter your english marks : "))
nep = int(input("Enter your nepali marks : "))
math = int(input("Enter your math marks : "))
soc = int(input("Enter your social marks : "))
acc = int(input("Enter your account marks : "))
comp = int(input("Enter your computer marks : "))

total = (eng + nep + math + soc + acc + comp)
per = (total / 600) * 100
gpa = (per / 100) * 4

br = "\n"

print(
    "Result of", name, br,
    "Total : ", total, br,
    "Percentage : ", per, "%", br,
    "GPA : ", gpa  
)

if gpa >= 3.6:
    print("Grade : A+")
elif gpa >= 3.2:
    print("Grade : A")
elif gpa >= 2.8:
    print("Grade : B+")
elif gpa >= 2.6:
    print("Grade : B")
elif gpa >= 1.8:
    print("Grade : C+")
elif gpa >= 1.2:
    print("Grade : C")
else:
    print("Fail")