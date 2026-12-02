"""
Collatz conjecture explorer: pick any positive integer, follow the rules, eventually reach 1.
Rules: if even -> n/2, if odd -> 3n+1
"""

def collatz_sequence(n):
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    return seq

def find_longest_sequence(limit):
    best_start, best_len = 1, 1
    for i in range(2, limit + 1):
        length = len(collatz_sequence(i))
        if length > best_len:
            best_start, best_len = i, length
    return best_start, best_len

if __name__ == "__main__":
    for n in [6, 27, 871]:
        seq = collatz_sequence(n)
        print(f"n={n}: {len(seq)} steps, peak={max(seq)}")
    start, length = find_longest_sequence(1000)
    print(f"\nLongest under 1000: n={start} with {length} steps")
