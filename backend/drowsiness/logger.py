import datetime
import os

LOG_PATH = "backend/drowsiness/logs.txt"

def log_event(event):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Ensure file exists
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

    with open(LOG_PATH, "a") as file:
        file.write(f"[{timestamp}] {event}\n")
