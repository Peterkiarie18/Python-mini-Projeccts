from playsound import playsound
import time


def timer(time_in_seconds):
    time_elapsed = 0

    while time_elapsed < time_in_seconds:
        time.sleep(1) #wait 1 second before continuing to next line
        time_elapsed += 1

        time_left = time_in_seconds - time_elapsed
        minutes_remaining = time_left // 60
        seconds_remaining = time_left % 60

        print(f"\rAlarm will ring in: {minutes_remaining:02d}:{seconds_remaining:02d}", end="")


    print("\nAlarm now ringing⏰⏰")
    playsound("dandadan.mp3")


minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))
total_seconds = minutes * 60 + seconds
timer(total_seconds)



