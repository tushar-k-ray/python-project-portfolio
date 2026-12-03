questions = (
    "How many elements are in the periodic table?",
    "Which animal lays the largest eggs?",
    "What is the most abundant gas in Earth's atmosphere?"
)

options = (
    ("A. 116", "B. 117", "C. 118", "D. 119"),
    ("A. Whale", "B. Crocodile", "C. Ostrich", "D. Elephant"),
    ("A. Nitrogen", "B. Oxygen", "C. Carbon Dioxide", "D. Argon")
)

answers = ("C", "C", "A")

def main() -> None:
    guesses = []
    score = 0
    for i in range(len(questions)):
        print(questions[i])
        for choice in options[i]:
            print(choice)
        guess = input("Enter your guess: ").upper()
        guesses.append(guess)
        if guess == answers[i]:
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")

    final_percentage = int((score / len(questions)) * 100)
    print(f"Your total score is {score}, you had {len(guesses)} guesses and your final percentage is {final_percentage}%")


if __name__ == "__main__":
    main()
