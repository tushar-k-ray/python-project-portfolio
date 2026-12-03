# =====================================================================
# Project 1: The Python Calculator
# =====================================================================

def calculate(operator: str, num1: float, num2: float) -> float | None:
    """Perform the requested arithmetic operation or return None on error."""
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            print("Cannot divide by zero!")
            return None
        return round(num1 / num2, 3)

    print(f"❌ Error: '{operator}' is not a valid arithmetic operator.")
    return None


def main() -> None:
    # Step 1: Capture the operational filter
    operator = input("Enter an operator (+ - * /): ").strip()

    # Step 2 & 3: Ingest input streams and typecast text strings directly to floats
    try:
        num1 = float(input("Enter the 1st number: "))
        num2 = float(input("Enter the 2nd number: "))
    except ValueError:
        print("Enter valid numbers!")
        return

    # Step 4 & 5: Execute calculation and display result
    result = calculate(operator, num1, num2)
    if result is not None:
        print(f"Result: {result}")


if __name__ == "__main__":
    main()
