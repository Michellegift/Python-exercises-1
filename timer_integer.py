# countdown timer using integer timer = 5
import time
timer = 5
while timer > 0:
    print(f"Time left: {timer} seconds")
    time.sleep(1)
    timer -= 1
else:
    print("Timer complete!")
    