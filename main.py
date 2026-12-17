import os

LINE = (
    "My human is on vacation, so I'm covering this inbox: "
    "I've read your email, sat on it for warmth, and will reply "
    "after my 16-hour nap if the tuna bribe clears."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
