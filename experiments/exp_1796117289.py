# Cellular automaton: Rule 30
# A one-dimensional CA famous for looking chaotic and random.

def rule30(cells, steps=20, width=41):
    if cells is None:
        cells = [0] * width
        cells[width // 2] = 1
    for _ in range(steps):
        print(''.join('#' if c else '.' for c in cells))
        new = [0] * width
        for i in range(1, width - 1):
            left, center, right = cells[i-1], cells[i], cells[i+1]
            pattern = (left << 2) | (center << 1) | right
            new[i] = (30 >> pattern) & 1
        cells = new

rule30(None, steps=20, width=61)
