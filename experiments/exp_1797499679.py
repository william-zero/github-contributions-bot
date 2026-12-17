# Conway's Game of Life — single step visualizer

def step(board):
    rows, cols = len(board), len(board[0])
    new = [[0]*cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            neighbors = sum(
                board[(r+dr) % rows][(c+dc) % cols]
                for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                if (dr, dc) != (0, 0)
            )
            if board[r][c] == 1:
                new[r][c] = 1 if neighbors in (2, 3) else 0
            else:
                new[r][c] = 1 if neighbors == 3 else 0
    return new

def render(board):
    return '\n'.join(''.join('█' if c else '·' for c in row) for row in board)

# Blinker (period-2 oscillator)
blinker = [
    [0,0,0,0,0],
    [0,0,1,0,0],
    [0,0,1,0,0],
    [0,0,1,0,0],
    [0,0,0,0,0],
]
print("Generation 0:")
print(render(blinker))
print("\nGeneration 1:")
print(render(step(blinker)))
print("\nGeneration 2 (back to start):")
print(render(step(step(blinker))))
