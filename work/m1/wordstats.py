"""Word statistics for a Project Gutenberg plain-text book.

Usage (run from the repo root):
    python work/m1/wordstats.py
"""

import csv
import string
from collections import Counter

# 30 common English words that carry little meaning on their own
STOP_WORDS = {
    "the", "and", "of", "to", "a", "in", "that", "it", "is", "was",
    "i", "he", "she", "his", "her", "for", "on", "with", "as", "had",
    "not", "but", "be", "at", "by", "this", "you", "they", "we", "my",
}

# Maps every punctuation character to None, so translate() deletes it
PUNCT_TABLE = str.maketrans("", "", string.punctuation)

BOOK_PATH = "data/pride_and_prejudice.txt"
TOP_CSV_PATH = "top_words.csv"

def load_book(path):
    """Return the book text between the Project Gutenberg START and END markers.

    The returned text starts on the line after the START marker and stops
    just before the END marker line.
    """
    with open(path, encoding="utf-8") as f:
        text = f.read()

    # Match on the wording only, so spacing around the asterisks doesn't matter
    start = text.find("START OF THE PROJECT GUTENBERG")
    end = text.find("END OF THE PROJECT GUTENBERG")
    if start == -1 or end == -1:
        raise ValueError("Could not find the Project Gutenberg START/END markers")

    # Skip past the rest of the START marker line
    body_start = text.find("\n", start) + 1
    return text[body_start:end]


def clean_words(text):
    """Lower-case the text, strip punctuation, and split it into a list of words."""
    return text.lower().translate(PUNCT_TABLE).split()


def remove_stop_words(words):
    """Return only the words that are not in STOP_WORDS."""
    return [w for w in words if w not in STOP_WORDS]


def average_length(words):
    """Return the mean length of the words, rounded to 2 decimal places."""
    return round(sum(len(w) for w in words) / len(words), 2)


def longest_words(counts, n=10):
    """Return the n longest distinct words from a Counter."""
    return sorted(counts, key=len, reverse=True)[:n]


def write_top_words(counts, path, n=100):
    """Write the n most common words and their counts to a CSV file."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["word", "count"])
        writer.writerows(counts.most_common(n))


def print_report(words, counts):
    """Print the summary statistics."""
    print("Total words:", len(words))
    print("Unique words:", len(set(words)))
    print("Average word length:", average_length(words))
    print("20 most common words (stop words removed):")
    for word, count in counts.most_common(20):
        print(f"  {word:<15} {count}")
    print("\n10 longest words (stop words removed):")
    for word in longest_words(counts, 10):
        print(f"  {word}")


def main():
    """Load the fixed book file, print the report, and write the CSV."""
    text = load_book(BOOK_PATH)
    words = clean_words(text)
    content = remove_stop_words(words)
    counts = Counter(content)

    print_report(words, counts)
    write_top_words(counts, TOP_CSV_PATH)
    print(f"\nWrote top 100 words to {TOP_CSV_PATH}")


if __name__ == "__main__":
    main()
