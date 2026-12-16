# A tiny experiment: how many ways can you shuffle a deck?
import math

deck_size = 52
shuffles = math.factorial(deck_size)
age_of_universe = 4.3e17  # seconds

# If you shuffled once per second since the Big Bang, what fraction of possibilities have you covered?
fraction = age_of_universe / shuffles

print(f"A standard deck has {deck_size} cards.")
print(f"Possible shuffles: {shuffles:.2e}")
print(f"If you shuffled once/sec since the Big Bang:")
print(f"  You'd have covered {fraction:.2e} of all possibilities.")
print(f"  That's essentially 0.000...0 (with ~{len(str(shuffles)) - 1} zeros) percent.")
print("Conclusion: every shuffle you've ever done is likely unique in the history of the universe.")
