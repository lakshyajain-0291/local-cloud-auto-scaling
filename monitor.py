import psutil
import time
import os

THRESHOLD = 75
TRIGGERED = False

while True:
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent

    print(f"CPU: {cpu}% | Memory: {mem}%")

    if (cpu > THRESHOLD or mem > THRESHOLD) and not TRIGGERED:
        print("Scaling triggered")
        os.system("python3 scale_to_gcp.py")
        TRIGGERED = True

    time.sleep(5)
