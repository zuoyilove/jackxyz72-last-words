#!/usr/bin/env python3
"""Last Words at One Percent — writes the phone battery's final line to /output/entry.txt."""
import os

LINE = "I held on all night just to die at 5:59, one minute before your 6 a.m. alarm. Good luck."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
