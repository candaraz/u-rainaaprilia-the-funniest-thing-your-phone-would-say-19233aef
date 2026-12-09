ENTRY = (
    "I'm the map. You texted 'five minutes away' 38 minutes ago "
    "and left the couch four minutes ago — she doesn't need GPS to know."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
