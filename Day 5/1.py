x = int(input("Enter your first number : "))
y = int(input("Enter your second number : "))

def add():
    total = x + y
    print(total)

def sub():
    total = x - y
    print(total)

def mul():
    total = x * y
    print(total)

def div():
    total = x / y
    print(total)
    
result = int(input("1. Add\n2. Subtract\n3. Multiply\n4. Divide\nEnter the number for result :"))

if result == 1:
    add()
elif result == 2:
    sub()
elif result == 3:
    mul()
elif result == 4:
    div()
