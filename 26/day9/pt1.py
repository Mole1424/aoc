from pathlib import Path

with Path("input.txt").open() as f:
    mainboard = [list(line) for line in f.read().splitlines()]

directions = [(1, 1), (0, 1), (-1, 1), (1, 0), (-1, 0), (1, -1), (0, -1), (-1, -1)]
updated = False

while not updated:
    for line in mainboard:
        for trace in line:
            if trace != ".":
                continue
            # ...
            updated = True

microseconds = 0
times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
