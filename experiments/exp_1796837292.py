"""
Conway's Game of Life - finding still lifes and oscillators
"""
import random

def step(board):
    rows, cols = len(board), len(board[0])
    new_board = [[0]*cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            neighbors = sum(
                board[(r+dr)%rows][(c+dc)%cols]
                for dr in [-1,0,1] for dc in [-1,0,1]
                if (dr,dc) != (0,0)
            )
            if board[r][c]:
                new_board[r][c] = 1 if neighbors in (2,3) else 0
            else:
                new_board[r][c] = 1 if neighbors == 3 else 0
    return new_board

def board_hash(board):
    return tuple(tuple(row) for row in board)

def classify_pattern(board, max_steps=100):
    seen = {}
    current = board
    for step_num in range(max_steps):
        h = board_hash(current)
        if h in seen:
            period = step_num - seen[h]
            if period == 0:
                return "still life"
            elif period == 1:
                return f"oscillator (period 1? odd)"
            else:
                return f"oscillator (period {period})"
        seen[h] = step_num
        current = step(current)
    return "unknown / possibly spaceship"

# Famous patterns
blinker = [[0,0,0],[1,1,1],[0,0,0]]
block = [[1,1],[1,1]]
glider = [[0,1,0],[0,0,1],[1,1,1]]

for name, pattern in [("blinker", blinker), ("block", block), ("glider", glider)]:
    # Pad to 10x10
    padded = [[0]*10 for _ in range(10)]
    for r,row in enumerate(pattern):
        for c,val in enumerate(row):
            padded[r+2][c+2] = val
    result = classify_pattern(padded)
    print(f"{name}: {result}")
