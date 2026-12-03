#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the phone battery's final line to /output/entry.txt.
Gate (RULES): UTF-8 text, 1-200 characters, not all whitespace, single line.
The line is the battery speaking in first person: it held on all night
only to die at 5:59, one minute before the owner's 6 a.m. alarm.
"""
import os

LINE = "I held on all night just to die at 5:59, one minute before your 6 a.m. alarm. Good luck."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
