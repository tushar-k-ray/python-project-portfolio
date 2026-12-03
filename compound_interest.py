def main() -> None:
    while True:
        try:
            principal = float(input("Enter principal: "))
            if principal >= 0:
                break
            print("Principal cannot be negative!")
        except ValueError:
            print("Enter valid principal!")

    while True:
        try:
            interest = float(input("Enter interest rate: "))
            if interest >= 0:
                break
            print("Interest rate cannot be negative!")
        except ValueError:
            print("Enter valid interest rate!")

    while True:
        try:
            time = int(input("Enter time elapsed: "))
            if time >= 0:
                break
            print("Time elapsed cannot be negative!")
        except ValueError:
            print("Enter valid time elapsed!")

    compound_interest = principal * (1 + interest / 100) ** time
    print(f"The total compound amount is ${compound_interest:.2f}")


if __name__ == "__main__":
    main()

