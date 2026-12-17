"""Write the pillow's midnight text to /output/entry.txt."""
import os

LINE = "u up? you flipped me to the cold side, drooled on it, then flipped me back like I'm a rental."
assert 1 <= len(LINE) <= 140 and LINE.endswith(".")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
