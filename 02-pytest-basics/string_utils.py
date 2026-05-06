# Reverses the order of words in a sentence: "hello world" -> "world hello".
def reverse_words(sentence):
    # split() splits on whitespace; reversed() flips the list; join() merges.
    return " ".join(reversed(sentence.split()))


# Counts vowels (a, e, i, o, u) in a string, case-insensitive.
def count_vowels(text):
    # Lower-case the text once, then count chars that are in "aeiou".
    return sum(1 for c in text.lower() if c in "aeiou")
