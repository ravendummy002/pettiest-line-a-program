"""Write the pettiest line a program ever delivered to /output/entry.txt.

The line is a single sentence, 103 characters, well inside the gate's
1-140 character limit: a music app that shuffles to the one song you
always skip, then rubs it in by calling the playlist "Your Favorites".
"""

import os

LINE = (
    "My music app shuffled straight to the one song I always skip, "
    "then named the playlist 'Your Favorites'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
