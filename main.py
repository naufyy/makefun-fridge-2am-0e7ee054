"""The Overtime Light — the fridge files its complaint at 2 AM."""

import os

ENTRY = (
    "2 AM, fourth opening tonight: I am filing for overtime, "
    "because even the milk clocked out hours ago."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
