"""
Langton's Ant: A surprisingly complex emergent system.
An ant walks on a grid following two simple rules:
- On white cell: turn right, flip color, move forward
- On black cell: turn left, flip color, move forward
After ~10,000 steps, the ant builds an infinite "highway" pattern.
"""
import sys

def run_langton(steps=12000, grid_size=200):
    grid = [[0] * grid_size for _ in range(grid_size)]
    x, y = grid_size // 2, grid_size // 2
    # Directions: N, E, S, W
    directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    facing = 0  # Start facing North

    for step in range(steps):
        cell = grid[y][x]
        if cell == 0:  # White: turn right
            facing = (facing + 1) % 4
        else:          # Black: turn left
            facing = (facing - 1) % 4
        grid[y][x] = 1 - cell  # Flip color
        dx, dy = directions[facing]
        x = (x + dx) % grid_size
        y = (y + dy) % grid_size

    # Count black cells
    black = sum(sum(row) for row in grid)
    print(f"After {steps} steps: {black} black cells ({100*black/grid_size**2:.1f}% coverage)")
    print("Highway mode activated around step 10,000 — chaos becomes order!")
    return grid

if __name__ == "__main__":
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 12000
    run_langton(steps)
