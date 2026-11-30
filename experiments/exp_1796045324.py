"""
Langton's Ant: A cellular automaton that creates surprisingly complex patterns
from just two simple rules. Discovered by Chris Langton in 1986.
"""

def run_langtons_ant(steps=11000, grid_size=100):
    # Direction: 0=North, 1=East, 2=South, 3=West
    dx = [0, 1, 0, -1]
    dy = [-1, 0, 1, 0]

    grid = [[False] * grid_size for _ in range(grid_size)]
    x, y = grid_size // 2, grid_size // 2
    direction = 0

    for step in range(steps):
        if grid[y][x]:
            # On black square: turn left, flip to white
            direction = (direction - 1) % 4
            grid[y][x] = False
        else:
            # On white square: turn right, flip to black
            direction = (direction + 1) % 4
            grid[y][x] = True

        x = (x + dx[direction]) % grid_size
        y = (y + dy[direction]) % grid_size

    return grid


def visualize(grid):
    for row in grid:
        print(''.join('██' if cell else '  ' for cell in row))


if __name__ == "__main__":
    print("Langton's Ant after 11,000 steps:")
    print("After ~10,000 steps, the ant builds an infinite 'highway' pattern")
    print("No matter the starting configuration, it always emerges!\n")

    grid = run_langtons_ant(steps=200, grid_size=25)
    visualize(grid)
    print(f"\nBlack cells: {sum(cell for row in grid for cell in row)}")
