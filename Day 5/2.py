num = int(input("Enter your USD amount :$"))

def npr():
    convert = num * 148.96
    print(convert)

def inr():
    convert = num * 92.88
    print(convert)

def yen():
    convert = num * 159.40
    print(convert)

def euro():
    convert = num * 0.92
    print(convert)

def ngultrum():
    convert = num * 93.26
    print(convert)

exchange = int(input("1. NPR(Nepali Rupees) \n2. INR(Indian Rupees) \n3. YEN(Japanese Currency) \n4. EURO(Germany Currency) \n5. ngultrum(Bhutan Currency) \nEnter a number to convert your amount : "))

if exchange == 1:
    npr()
elif exchange == 2:
    inr()
elif exchange == 3:
    yen()
elif exchange == 4:
    euro()
elif exchange == 5:
    ngultrum()