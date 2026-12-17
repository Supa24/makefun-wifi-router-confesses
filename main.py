"""Router confession, deadpan: it clocks out, it does not crash."""
import os

LINE = (
    "Confession: I don't crash at 11:47 p.m., I clock out — that's when "
    "your 4K movie, three phone updates, and the microwave all clock in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
