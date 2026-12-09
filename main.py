ENTRY = (
    "I'm your phone: 47 minutes on this toilet, your legs are numb, "
    "your meeting started 12 minutes ago — and I'm 'the distraction'?"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
