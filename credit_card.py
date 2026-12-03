def is_valid_luhn(raw_number: str) -> bool | None:
    """Validate a credit card number using Luhn checksum.

    Returns None for invalid format/length, True if valid, False otherwise.
    """
    clean_number = raw_number.replace("-", "").replace(" ", "")
    if not clean_number.isdigit() or not (13 <= len(clean_number) <= 19):
        return None

    rev_number = clean_number[::-1]
    total = 0
    for count, digit_char in enumerate(rev_number, start=1):
        digit = int(digit_char)
        if count % 2 == 0:
            temp = digit * 2
            if temp > 9:
                temp -= 9
            total += temp
        else:
            total += digit

    return total % 10 == 0


def main() -> None:
    raw_number = input("Enter your credit card number: ")
    result = is_valid_luhn(raw_number)
    if result is None:
        print("Invalid credit card format! Please enter 13-19 digits.")
    elif result:
        print(f"The credit card number {raw_number} is valid")
    else:
        print(f"The credit card number {raw_number} is invalid")


if __name__ == "__main__":
    main()

