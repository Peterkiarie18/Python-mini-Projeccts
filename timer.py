from playsound import playsound
import time

CLEAR = "\033[2J" #clears terminal before executing our code
CLEAR_AND_RETURN = "\033[H"

def timer(seconds):
    time_elapsed = 0

    print(CLEAR)
    while time_elapsed < seconds:
        time.sleep(1) #wait 1 second before continuing to next line
        time_elapsed += 1

        time_left = seconds - time_elapsed
        minutes_remaining = time_left // 60
        seconds_remaining = time_left % 60

        print(f"{CLEAR_AND_RETURN}Alarm will ring in: {minutes_remaining:02d}:{seconds_remaining:02d}")

    playsound("dandadan.mp3")
    time.sleep(3)
    quit()

minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))
total_seconds = minutes * 60 + seconds
timer(total_seconds)

