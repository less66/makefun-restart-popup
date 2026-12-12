import os

LINE = (
    "Restart required to install updates. Yes, we saw the unsaved thesis, "
    "the 40 open tabs, and the meeting in two minutes — that's why it's now. "
    "[Restart now] [Ask again in 10 minutes, forever]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
