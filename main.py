"""One-line Yelp review from a game character rating its player."""

import os


def build_review():
    rating = "★☆☆☆☆"
    opener = "As your knight, I died to that same rolling boulder 14 times"
    player_habit = "while you checked your phone and called it 'strategy.'"
    closer = (
        "My sword arm aches, my soul is a loading screen. "
        "Would not respawn."
    )
    review_parts = [rating, "—", opener, player_habit, closer]
    return " ".join(review_parts)


def write_entry(text):
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return path
        except OSError:
            continue
    raise OSError("No writable output directory found")


def main():
    review = build_review()
    assert len(review) <= 199, len(review)
    write_entry(review)


if __name__ == "__main__":
    main()
