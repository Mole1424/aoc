from pathlib import Path

with Path("input.txt").open() as f:
    grid = [[c == "#" for c in line] for line in f.read().splitlines()]

num_squares = 0
for x in range(len(grid)):
    for y in range(len(grid[0])):
        if not grid[x][y]:
            continue
        for side in range(1, min(len(grid[0]) - x, len(grid) - y)):
            num_squares += (
                grid[x + side][y] and grid[x][y + side] and grid[x + side][y + side]
            )

print(num_squares)
