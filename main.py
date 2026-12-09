"""Your cat's one-line review of your life choices: eighteen hours of
sleep on a warm laptop, zero promotions, and a human who calls standing
up to eat a career. The cat has questions.
"""

import os

LINE = (
    "You work late, eat standing up, and call this a life. I sleep "
    "eighteen hours a day on your warm laptop and have never once "
    "been promoted. Who is the pet here?"
)


def cats_review() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 158 characters, in the cat's own voice


if __name__ == "__main__":
    cats_review()
