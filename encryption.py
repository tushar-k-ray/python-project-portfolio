import random
import string

def main() -> None:
    # Row 1: A clean list of all possible characters (letters, numbers, punctuation, spaces)
    # string.printable contains letters, digits, punctuation, and whitespace
    chars = list(string.printable.strip() + " ")

    # Row 2: A copy of Row 1 that we completely scramble up!
    key = chars.copy()
    random.shuffle(key)
    secret_char = ""

    user = input("Enter your message: ")
    for i in user:
        if i in chars:
            index = chars.index(i)
            secret_char += key[index]
        else:
            secret_char += i

    print(f"Encrypted message: {secret_char}")

    decrypt = ""
    for i in secret_char:
        if i in key:
            index = key.index(i)
            decrypt += chars[index]
        else:
            decrypt += i

    print(f"Decrypted message: {decrypt}")


if __name__ == "__main__":
    main()
