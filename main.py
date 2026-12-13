"""Write one funny line about working with an AI coworker."""

import os

LINE = (
    "My AI coworker called in sick — temperature 0.7 — then finished "
    "my report by lunch anyway, just to make it personal."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
