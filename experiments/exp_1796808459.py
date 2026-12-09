"""
Cellular automaton Rule 110 — proven Turing complete in 2004.
A single row of bits evolves by one rule: for each cell, 
look at it and its two neighbors, map the 3-bit pattern to a new state.
"""

RULE = 110
RULE_TABLE = {(i >> j & 1) for i in range(8) if RULE >> i & 1 for j in range(3)}
RULE_MAP = {(a, b, c): 1 if (a*4 + b*2 + c) in {i for i in range(8) if RULE >> i & 1} else 0
            for a in range(2) for b in range(2) for c in range(2)}

def step(cells):
    n = len(cells)
    return [RULE_MAP[(cells[(i-1) % n], cells[i], cells[(i+1) % n])] for i in range(n)]

def display(cells):
    return ''.join('█' if c else ' ' for c in cells)

WIDTH = 60
STEPS = 20

# Start with a single live cell on the right
cells = [0] * WIDTH
cells[-3] = 1

for _ in range(STEPS):
    print(display(cells))
    cells = step(cells)
