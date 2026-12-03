menu = {
    "pizza": 5.99,
    "nachos": 4.50,
    "popcorn": 6.00,
    "soda": 2.50
}

def main() -> None:
    cart = []
    print("========MENU========")
    for item, price in menu.items():
        print(f"{item}: ${price:.2f}")

    while True:
        food = input("Enter food to add in cart(q to quit): ").strip().lower()
        if food == 'q':
            break
        if food in menu:
            cart.append(food)
        else:
            print("Enter valid food item!")

    final_bill = sum(menu[item] for item in cart)
    print(f"The final bill is ${final_bill:.2f}")


if __name__ == "__main__":
    main()
