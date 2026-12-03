import random
choice = ("rock", "paper", "scissors")
def main() -> None:
    while True:
        player_choice = input("Enter your choice(rock,paper,scissors,q(quit)):").lower()
        if player_choice == 'q':
            print("Thanks for playing")
            break
        if player_choice in choice:
            computer_choice = random.choice(choice)
            if player_choice == computer_choice:
                print(f"Draw! You both chose {player_choice}")
            elif (computer_choice == "rock" and player_choice == "paper") or (computer_choice == "paper" and player_choice == "scissors") or (computer_choice == "scissors" and player_choice == "rock"):
                print(f"You win! {player_choice} beats {computer_choice}")
            else:
                print(f"You lose! {computer_choice} beats {player_choice}")
        else:
            print("Enter valid choice!")


if __name__ == "__main__":
    main()
