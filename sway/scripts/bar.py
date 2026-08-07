import datetime
import subprocess
import time
import sys
import os
import json


def label() -> str:
    now = datetime.datetime.now()
    volume_json_raw = subprocess.check_output(
        ["pactl", "-f", "json", "get-sink-volume", "@DEFAULT_SINK@"],
        text=True
    )
    volume_json = json.loads(volume_json_raw)
    volume = volume_json["volume"]["front-left"]["value_percent"]

    icons = [
        "\\(^-^)/",
        "ฅ(^•ﻌ•^ฅ)",
        "¯\_(ツ)_/¯"
    ]
    
    hour = str(now.hour)
    if len(hour) == 1:
        hour = "0" + hour

    minute = str(now.minute)
    if len(minute) == 1:
        minute = "0" + minute

    battery = subprocess.check_output(
        ["cat", "/sys/class/power_supply/BAT1/capacity"],
        text=True
    )
    battery = int(battery)

    out = f"volume: {volume} | battery: {battery}% | {icons[2]} | {now.day}.{now.month}.{now.year} | {now.hour}:{minute}"

    return out


while True:
    print(label())
    sys.stdout.flush()
    time.sleep(0.5)
