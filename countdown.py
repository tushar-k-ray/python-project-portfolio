import time

def format_seconds(total_seconds: int) -> str:
    """Format a non-negative number of seconds as HH:MM:SS."""
    seconds = total_seconds % 60
    minutes = (total_seconds // 60) % 60
    hours = total_seconds // 3600
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def main() -> None:
    while True:
        try:
            user_input = int(input("Enter time in seconds: "))
            if user_input >= 0:
                for i in range(user_input, -1, -1):
                    print(format_seconds(i), end="\r", flush=True)
                    if i > 0:
                        time.sleep(1)
                print("\nTime's Up!")
                break
            print("Time cannot be negative!")
        except ValueError:
            print("Enter valid time!")


if __name__ == "__main__":
    main()

