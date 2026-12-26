"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself the scarf makes me look put together, then at 8:26 "
    "it catches in the train door and I bow to the carriage."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
