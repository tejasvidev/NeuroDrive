import winsound

ALARM_PATH = "backend/drowsiness/alarm.wav"

def start_alarm():
    """
    Start a looping alarm sound (non-blocking).
    """
    winsound.PlaySound(ALARM_PATH, winsound.SND_ASYNC | winsound.SND_LOOP)

def stop_alarm():
    """
    Stop any currently playing alarm sound.
    """
    winsound.PlaySound(None, winsound.SND_PURGE)
