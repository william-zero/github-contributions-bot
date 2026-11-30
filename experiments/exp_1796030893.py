"""
Collatz Conjecture Explorer
Take any positive integer: if even, divide by 2; if odd, multiply by 3 and add 1.
Repeat until you reach 1. Nobody has proven this always terminates — but it always does.
"""

def collatz_sequence(n):
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    return seq

def find_longest_collatz(limit=1000):
    longest = max(range(1, limit + 1), key=lambda n: len(collatz_sequence(n)))
    seq = collatz_sequence(longest)
    return longest, len(seq), max(seq)

if __name__ == "__main__":
    start, length, peak = find_longest_collatz()
    print(f"Most stubborn number under 1000: {start}")
    print(f"Steps to reach 1: {length}")
    print(f"Highest value reached: {peak:,}")
    print()
    print("First 20 steps for 27 (famous for its long journey):")
    seq27 = collatz_sequence(27)
    print(" -> ".join(map(str, seq27[:20])), "-> ...")
    print(f"Total steps: {len(seq27)}, Peak: {max(seq27):,}")
