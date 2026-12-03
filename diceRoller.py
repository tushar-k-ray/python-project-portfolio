import random

dice_art = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘",
    ),
    2: (
        "┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘",
    ),
    3: (
        "┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘",
    ),
    4: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    5: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    6: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
}

def roll_dice(num_of_dice: int) -> list[int]:
    """Return a list of random die values for the requested number of dice."""
    return [random.randint(1, 6) for _ in range(num_of_dice)]


def main() -> None:
    try:
        num_of_dice = int(input("How many dice?: "))
    except ValueError:
        print("Enter a valid integer!")
        return

    if num_of_dice <= 0:
        print("Number of dice must be greater than 0!")
        return

    dice = roll_dice(num_of_dice)

    for line_index in range(5):
        for die_value in dice:
            # Print the specific line for each die, end with a space
            print(dice_art[die_value][line_index], end="  ")
        # Move to the next line after printing one row of all dice
        print()

    total = sum(dice)
    print(f"Total: {total}")


if __name__ == "__main__":
    main()
