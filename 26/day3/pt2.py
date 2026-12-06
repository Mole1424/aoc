from pathlib import Path

with Path("input.txt").open() as f:
    grid = [[c == "#" for c in line] for line in f.read().splitlines()]

num_squares = 0
for x in range(len(grid)):
    for y in range(len(grid[0])):
        if not grid[x][y]:
            continue
        for dx in range(len(grid) - x):
            for dy in range(1, len(grid[0]) - y):
                if x - dy < 0 or x + dx - dy < 0:
                    continue
                try:
                    num_squares += (
                        grid[x + dx][y + dy]
                        and grid[x - dy][y + dx]
                        and grid[x + dx - dy][y + dx + dy]
                    )
                except IndexError:
                    pass
