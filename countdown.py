import time

while True:
    try:
        user_input = int(input("Enter time in seconds: "))
        if user_input >= 0:
            for i in range(user_input, -1, -1):
                seconds = i % 60
                minutes = (i // 60) % 60
                hour = i // 3600
                print(f"{hour:02d}:{minutes:02d}:{seconds:02d}", end="\r", flush=True)
                time.sleep(1)
            print("Time's Up!")
            break
        print("Time cannot be negative!")
    except ValueError:
        print("Enter valid time!")

