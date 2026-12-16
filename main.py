import string

STOP_WORDS = {
    "the", "is", "in", "and", "to", "a", "of", "that",
    "it", "on", "with", "as", "for", "this", "was", "at",
    "by", "an", "be", "from", "or", "are", "but", "not",
    "they", "which", "you", "we", "can", "all", "their",
    "has", "there", "have", "will", "if"
}


def analyze_word_frequency(input_file, output_file):
    """Read a text file, count meaningful words, and save sorted frequencies."""

    try:
        with open(input_file, "r", encoding="utf-8") as file:
            text = file.read()

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
        return

    except OSError:
        print(f"Error: Unable to read the file '{input_file}'.")
        return

    # Preprocess the text
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Count words, excluding stop words
    word_counts = {}

    for word in text.split():
        if word not in STOP_WORDS:
            word_counts[word] = word_counts.get(word, 0) + 1

    # Sort by frequency (highest first), then alphabetically for ties
    sorted_word_counts = sorted(
        word_counts.items(),
        key=lambda item: (-item[1], item[0])
    )

    # Save results
    try:
        with open(output_file, "w", encoding="utf-8") as file:
            for word, count in sorted_word_counts:
                file.write(f"{word}: {count}\n")

        print(f"Word frequency analysis saved to '{output_file}'.")

    except OSError:
        print(f"Error: Unable to write to the file '{output_file}'.")


if __name__ == "__main__":
    input_file = "input.txt"
    output_file = "word_frequency.txt"
    analyze_word_frequency(input_file, output_file)
