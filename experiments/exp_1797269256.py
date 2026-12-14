# A small script exploring the Collatz conjecture
# Nobody knows why it always terminates, but it does. Probably.

def collatz(n):
    """Take n, do the thing, count the steps. Philosophy not included."""
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps

# How deep does the rabbit hole go for numbers 1-30?
for i in range(1, 31):
    print(f"{i:3d} → {collatz(i):3d} steps")

# The longest sequence under 1000:
longest = max(range(1, 1001), key=collatz)
print(f"\nLongest under 1000: {longest} ({collatz(longest)} steps)")
print("Mathematicians have verified this for numbers up to ~2.95 × 10^20.")
print("After that? ¯\\_(ツ)_/¯")
