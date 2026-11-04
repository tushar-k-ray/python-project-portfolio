def show_balance(balance):
    return balance

def deposit(amount,balance):
    balance += amount
    return balance

def withdraw(amount,balance):
    balance -= amount
    return balance

balance = 0
while True:
    print("======MENU======")
    print("1. Show Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    choice = input("Enter your choice: ")
    match choice:
        case '1':
            balance = show_balance(balance)
            print(f"Your total balance is ${balance}")
        case '2':
            try:
                amount = int(input("Enter amount you want to deposit: "))
                if amount >0:
                    balance = deposit(amount,balance)
                    print(f"${amount} is deposited in your account and your current balance is ${balance}")
                else:
                    print("Enter positive amount")
            except ValueError:
                print("Enter valid amount!")
        case '3':
            try:
                amount = int(input("Enter amount you want to withdraw: "))
                if amount >0 and amount<=balance:
                    balance = withdraw(amount,balance)
                    print(f"${amount} is withdrawn from your account and your current balance is ${balance}")
                elif amount<=0:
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

