menu = {
    "pizza": 5.99,
    "nachos": 4.50,
    "popcorn": 6.00,
    "soda": 2.50
}

cart = []
print("========MENU========")
for i in menu:
    print(f"{i}: ${menu[i]}")
while True:

    food = input("Enter food to add in cart(q to quit): ").lower()
    if food!='q':
        if food in menu:
            cart.append(food)
        else:
            print("Enter valid food item!")
    else:
        break

final_bill = 0
for i in cart:
    final_bill += menu[i]

print(f"The final bill is {final_bill}")
