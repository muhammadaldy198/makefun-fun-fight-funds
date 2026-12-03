import os

SLOGAN = "Fun. Fight. Funds."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SLOGAN)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
