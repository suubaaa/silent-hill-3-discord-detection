from pypresence import Presence
import psutil
import random
import time

rpc = Presence("1506110273541505164") # silent hill 3 discord app 
rpc.connect()

states = [
    "Heather is having a bad day..", 
    "I should not be here..", 
    "Where am I even going??",
    "Trying not to shit my pants", 
    "Something is behind me...", 
    "Heather is having a REALLY bad day..."
    ]

def is_running():
    for x in psutil.process_iter():
        if x.name() == "sh3.exe":
            return True
    return False

def main():
    was_running = False

    while True:
        running = is_running()

        if running and not was_running:
            rpc.update(
                details = "Silent Hill 3",
                state = random.choice(states),
                large_image = "icon"
            )
            was_running = True
        else:
            if was_running and not running:
                rpc.clear()
                was_running = False
            
        time.sleep(10)

if __name__ == "__main__": 
    main()