import os

LINE = "Sorry I'm late — my alarm clock hit snooze on me this morning, and I had to respect the audacity."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
