"""The funniest one-line excuse a Wi-Fi router gives for dropping your call."""

import os

LINE = "Sorry I dropped your call — I saw 'quick sync?' coming and my firmware chose mercy."


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
