import random

lowest_num = 1
highest_num = 100

answer = random.randint(lowest_num,highest_num)

guesses = 0
is_running = True

while is_running:
    try:
        guess = int(input("Enter your guess: "))
        if guess>=lowest_num and guess<=highest_num:
            guesses+=1
            if guess < answer:
                print("Too low! Try again.")
            elif guess > answer:
                print("Too high! Try again.")
            else:
                print("Yay! You guessed the correct answer")
                is_running = False
        else:
            print(f"Please guess a number between {lowest_num} and {highest_num}!")
    except ValueError:
        print("Enter valid input!")
