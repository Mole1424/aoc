from pathlib import Path

with Path("input.txt").open() as f:
    program = f.read().strip()

distance = 0
waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
current = "r"
program = sorted(program, key=lambda x: 6 if x == "r" else waypoints[x], reverse=True)
print(program)
for move in program:
    current_distance = waypoints[move] - waypoints[current]
    if current_distance <= 0:
        current_distance += 6
    distance += current_distance
    current = move

print(distance)
