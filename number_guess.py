import random

def main() -> None:
    lowest_num = 1
    highest_num = 100

    answer = random.randint(lowest_num, highest_num)

    guesses = 0
    is_running = True

    while is_running:
        try:
            guess = int(input("Enter your guess: "))
            if lowest_num <= guess <= highest_num:
                guesses += 1
                if guess < answer:
                    print("Too low! Try again.")
                elif guess > answer:
                    print("Too high! Try again.")
                else:
                    print(f"Yay! You guessed the correct answer in {guesses} guesses")
                    is_running = False
            else:
                print(f"Please guess a number between {lowest_num} and {highest_num}!")
        except ValueError:
            print("Enter valid input!")


if __name__ == "__main__":
    main()
