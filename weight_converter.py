try:
    weight = float(input("Enter your weight: "))
    unit = input("What is the unit of the weight entered(L-lbs/K-kgs): ")
    unit = unit.upper()
    if unit == 'L':
        result = weight*0.4535
        rounded_result = round(result,3)
        print(f"Your weight is {weight}lbs and {rounded_result}kgs")
    elif unit == 'K':
        result = weight*2.205
        rounded_result = round(result,3)
        print(f"Your weight is {weight}kgs and {rounded_result}lbs")
    else:
        print("Enter valid unit!")

except ValueError:
    print("Enter valid weight!")

