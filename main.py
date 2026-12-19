import os

LINE = "Day 3 of renaming one file: 47 tabs open, a migration plan drafted, and the file is now called final_v2_REAL."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
