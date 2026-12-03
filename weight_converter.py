def convert_weight(weight: float, unit: str) -> tuple[float, str] | None:
    """Convert weight between lbs ('L') and kgs ('K')."""
    unit = unit.strip().upper()
    if unit == 'L':
        return round(weight * 0.45359237, 3), 'kgs'
    if unit == 'K':
        return round(weight * 2.20462262, 3), 'lbs'
    return None


def main() -> None:
    try:
        weight = float(input("Enter your weight: "))
        if weight < 0:
            print("Weight cannot be negative!")
            return
        unit = input("What is the unit of the weight entered(L-lbs/K-kgs): ").strip().upper()
        converted = convert_weight(weight, unit)
        if converted is not None:
            result, target_unit = converted
            source_unit = 'lbs' if unit == 'L' else 'kgs'
            print(f"Your weight is {weight}{source_unit} and {result}{target_unit}")
        else:
            print("Enter valid unit!")
    except ValueError:
        print("Enter valid weight!")


if __name__ == "__main__":
    main()

