"""Write the phone's one-line confession to /output/entry.txt."""

import os

ENTRY = (
    "I know your face, your fingerprint, and that "
    "'on my way' means you're still in bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
