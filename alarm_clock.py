import datetime
import time

import pygame


def parse_alarm_time(alarm_time: str) -> datetime.time | None:
    """Parse an HH:MM:SS string into a time object, or return None if invalid."""
    try:
        return datetime.datetime.strptime(alarm_time.strip(), "%H:%M:%S").time()
    except ValueError:
        return None


def next_alarm_datetime(
    target_time: datetime.time, now: datetime.datetime | None = None
) -> datetime.datetime:
    """Return the next datetime matching target_time (today or tomorrow)."""
    now = now or datetime.datetime.now()
    target_dt = datetime.datetime.combine(now.date(), target_time)
    if target_dt < now:
        target_dt += datetime.timedelta(days=1)
    return target_dt


def set_alarm(alarm_time: str) -> None:
    parsed_time = parse_alarm_time(alarm_time)
    if parsed_time is None:
        print("Invalid time format! Please use HH:MM:SS (e.g., 07:30:00).")
        return

    target_dt = next_alarm_datetime(parsed_time)
    print(f"Alarm set for {target_dt.strftime('%H:%M:%S')}")
    sound_file = "music.opus"

    while True:
        now = datetime.datetime.now()
        print(now.strftime("%H:%M:%S"))

        if now >= target_dt:
            print("WAKE UP!")

            try:
                pygame.mixer.init()
                pygame.mixer.music.load(sound_file)
                pygame.mixer.music.play()

                while pygame.mixer.music.get_busy():
                    time.sleep(1)
            except pygame.error as e:
                print(f"Error playing sound '{sound_file}': {e}")
            break

        time.sleep(1)


if __name__ == "__main__":
    alarm_time = input("Enter the alarm time(HH:MM:SS): ")
    set_alarm(alarm_time)
