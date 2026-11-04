# =====================================================================
# Project 1: The Python Calculator
# =====================================================================

# Step 1: Capture the operational filter
operator = input("Enter an operator (+ - * /): ")

# Step 2 & 3: Ingest input streams and typecast text strings directly to floats
num1 = float(input("Enter the 1st number: "))
num2 = float(input("Enter the 2nd number: "))

# Step 4: Conditional routing matrix
if operator == "+":
    result = num1 + num2
    print(f"Result: {result}")

elif operator == "-":
    result = num1 - num2
    print(f"Result: {result}")

elif operator == "*":
    result = num1 * num2
    print(f"Result: {result}")

elif operator == "/":
    # A standard division execution path
    if num2!=0:
        result = num1 / num2
        # Step 5: Polishing precision down to 3 decimal places using round()
        rounded_result = round(result, 3)
        print(f"Result: {rounded_result}")
    else:
        print("Cannot divide by zero!")
else:
    # Defensive fallback for invalid operator tokens
    print(f"❌ Error: '{operator}' is not a valid arithmetic operator.")
