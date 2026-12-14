names = ["Tomato soup", "Spring rolls", "Fried rice",
         "Paneer curry", "Grilled chicken", "Ice cream", "Tea"]
prices = [250, 300, 450, 500, 650, 200, 50]

def displayMenu():

    print("Food Menu""\n")

    for i in range(len(names)):
        print(i+1, names[i], "-Rs.", prices[i])

    print("\n""0. Finish Order")

print("\n")

def take_order():
    subtotal = 0

    while True:
        displayMenu()
        choice = int(input("Choose item number: "))

        if choice == 0:
            break

        if choice >= 1 and choice <= 7:
            quantity = int(input("Quantity: "))
            subtotal = subtotal + prices[choice - 1] * quantity
        else:
            print("Invalid choice")

    return subtotal

def generate_bill(subtotal):
    if subtotal > 2000:
        discount = subtotal * 0.10
    elif subtotal > 1000:
        discount = subtotal * 0.05
    else:
        discount = 0

    after_discount = subtotal - discount
    vat = after_discount * 0.13
    total = after_discount + vat

    print("Subtotal:", subtotal)
    print("Discount:", discount)
    print("VAT:", vat)
    print("Final amount:", total)

bill = take_order()
generate_bill(bill)
