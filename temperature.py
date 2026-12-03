def main() -> None:
    try:
        temp = float(input("Enter the temperature: "))
    except ValueError:
        print("Enter valid temperature!")
    else:
        unit = input("Enter the unit of temperature(C/F): ").strip().upper()
        if unit == 'C':
            result = (temp * 9 / 5) + 32
            rounded_result = round(result, 3)
            print(f"Your temperature is {temp}°C and {rounded_result}°F")
        elif unit == 'F':
            result = (temp - 32) * 5 / 9
            rounded_result = round(result, 3)
            print(f"Your temperature is {temp}°F and {rounded_result}°C")
        else:
            print("Enter valid unit!")


if __name__ == "__main__":
    main()
