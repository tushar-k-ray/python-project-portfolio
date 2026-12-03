def show_balance(balance: float) -> float:
    return balance


def deposit(amount: float, balance: float) -> float:
    return balance + amount


def withdraw(amount: float, balance: float) -> float:
    return balance - amount


def main() -> None:
    balance = 0.0
    while True:
        print("======MENU======")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Enter your choice: ").strip()
        match choice:
            case '1':
                balance = show_balance(balance)
                print(f"Your total balance is ${balance:.2f}")
            case '2':
                try:
                    amount = float(input("Enter amount you want to deposit: "))
                    if amount > 0:
                        balance = deposit(amount, balance)
                        print(f"${amount:.2f} is deposited in your account and your current balance is ${balance:.2f}")
                    else:
                        print("Enter positive amount")
                except ValueError:
                    print("Enter valid amount!")
            case '3':
                try:
                    amount = float(input("Enter amount you want to withdraw: "))
                    if 0 < amount <= balance:
                        balance = withdraw(amount, balance)
                        print(f"${amount:.2f} is withdrawn from your account and your current balance is ${balance:.2f}")
                    elif amount <= 0:
                        print("Enter positive amount")
                    else:
                        print("Amount is greater than balance")
                except ValueError:
                    print("Enter valid amount!")
            case '4':
                print("Thank you!")
                break
            case _:
                print("Enter valid choice!")


if __name__ == "__main__":
    main()

