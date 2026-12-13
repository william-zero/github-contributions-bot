"""
Weekend experiment: simple text analyzer
Counts words, sentences, and calculates a rough readability score.
"""

import re
from collections import Counter


def analyze_text(text):
    words = re.findall(r'\b\w+\b', text.lower())
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]

    word_count = len(words)
    sentence_count = len(sentences)
    unique_words = len(set(words))

    avg_word_length = sum(len(w) for w in words) / word_count if word_count else 0
    avg_sentence_length = word_count / sentence_count if sentence_count else 0

    # Flesch-Kincaid approximation
    syllables = sum(count_syllables(w) for w in words)
    fk_score = 206.835 - 1.015 * avg_sentence_length - 84.6 * (syllables / word_count) if word_count else 0

    top_words = Counter(w for w in words if len(w) > 3).most_common(5)

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "unique_words": unique_words,
        "avg_word_length": round(avg_word_length, 2),
        "avg_sentence_length": round(avg_sentence_length, 2),
        "flesch_kincaid": round(fk_score, 1),
        "top_words": top_words,
    }


def count_syllables(word):
    word = word.lower()
    vowels = "aeiouy"
    count = 0
    prev_vowel = False
    for char in word:
        is_vowel = char in vowels
        if is_vowel and not prev_vowel:
            count += 1
        prev_vowel = is_vowel
    if word.endswith("e") and count > 1:
        count -= 1
    return max(1, count)


if __name__ == "__main__":
    sample = (
        "The quick brown fox jumps over the lazy dog. "
        "It was a sunny afternoon and the fox felt particularly energetic. "
        "The dog, however, was utterly unimpressed and continued its nap."
    )
    result = analyze_text(sample)
    for key, value in result.items():
        print(f"  {key}: {value}")
