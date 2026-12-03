def main() -> None:
    foods = []
    prices = []

    while True:
        food = input("Enter a food to buy(q to quit): ")
        if food.lower() == 'q':
            break
        while True:
            try:
                price = float(input(f"Enter price of {food}: $"))
                if price >= 0:
                    break
                print("Price cannot be negative!")
            except ValueError:
                print("Enter valid price!")
        foods.append(food)
        prices.append(price)

    print("\n--- YOUR CART ---")
    for i in range(len(foods)):
        print(f"{foods[i]}: ${prices[i]:.2f}")
    print(f"Total bill: {sum(prices):.2f}")
    print("-----------------")


if __name__ == "__main__":
    main()
