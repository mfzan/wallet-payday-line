import os

LINE = (
    "I held $1,840 at 09:00; rent took $950, the card minimum took $612, "
    "groceries took $271 \u2014 now I'm mostly loyalty cards."
)


def main() -> None:
    os.umask(0o022)
    try:
        os.makedirs("/output", exist_ok=True)
    except PermissionError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
