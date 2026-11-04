raw_number = input("Enter your credit card number: ")
clean_number = raw_number.replace("-", "").replace(" ", "")

if not clean_number.isdigit():
    print("Invalid credit card format! Please enter digits only.")
else:
    rev_number = clean_number[::-1]
    count = 0
    total = 0
    for i in rev_number:
        count += 1
        if count % 2 == 0:
            i = int(i)
            temp = i * 2
            if temp > 9:
                temp = temp - 9
            total += temp
        else:
            total += int(i)

    if total % 10 == 0:
        print(f"The credit card number {raw_number} is valid")
    else:
        print(f"The credit card number {raw_number} is invalid")

