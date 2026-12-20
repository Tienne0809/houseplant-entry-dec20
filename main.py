"""One Line From a Houseplant That Has Given Up.

Writes the single spoken line to /output/entry.txt (UTF-8, one line).
"""

LINE = "Don't rush — I've adjusted to being watered on the 'oh no, the plant!' schedule, and the dust on my leaves gets more sun than I do."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        raise
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
