user = "ram", "shyam", "hari", "sita", "hanuman"
pasw = "ram1", "shyam1", "hari1", "sita1", "hanuman1"

username = input("Username : ")
password = input("Password : ")
check = True

for i in range(len(user)):
    if username == user[i] and password == pasw[i]:
        print("Login Successfull")
        check = False
        break
    else:
        print("Error")
        check = True
        break