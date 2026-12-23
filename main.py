#!/usr/bin/env python3
"""Writes the elevator's one-line excuse to /output/entry.txt."""
import os  # stdlib only; deterministic, no network

LINE = (
    "I stopped between 6 and 7: the twins press every button, Dad films "
    "it for strangers, and for once I wanted an audience that couldn't "
    "leave at their floor."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
