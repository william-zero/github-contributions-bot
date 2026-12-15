"""
anagram_detective.py
Finds anagrams and treats each discovery as a minor conspiracy.
"""

from collections import Counter
from itertools import permutations


def are_anagrams(word1: str, word2: str) -> bool:
    """Returns True if the words are anagrams. Reports findings neutrally."""
    return Counter(word1.lower().replace(' ', '')) == Counter(word2.lower().replace(' ', ''))


def find_anagrams_in_list(word: str, word_list: list[str]) -> list[str]:
    """Find all anagrams of a word in a list. Treats each match as suspicious."""
    return [w for w in word_list if are_anagrams(word, w) and w.lower() != word.lower()]


def suspicious_pairs() -> list[tuple[str, str]]:
    """Famous anagram pairs that feel like they were planned."""
    return [
        ("listen", "silent"),
        ("astronomer", "moon starer"),
        ("school master", "the classroom"),
        ("dirty room", "dormitory"),
        ("conversation", "voices rant on"),
        ("eleven plus two", "twelve plus one"),
        ("George Bush", "He bugs Gore"),
        ("debit card", "bad credit"),
    ]


if __name__ == "__main__":
    print("=== Known Suspicious Anagram Pairs ===")
    for a, b in suspicious_pairs():
        status = "✓ CONFIRMED" if are_anagrams(a, b) else "✗ DEBUNKED"
        print(f"  '{a}' ↔ '{b}': {status}")
    
    print("\n=== Testing Custom Words ===")
    words = ["silent", "enlist", "tinsel", "listen", "inlets", "cat", "act", "tac"]
    target = "listen"
    found = find_anagrams_in_list(target, words)
    print(f"  Anagrams of '{target}': {found}")
    print(f"  (They've been rearranging themselves this whole time.)")
