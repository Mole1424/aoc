from collections import deque
from pathlib import Path

with Path("input.txt").open() as f:
    split_mazes = []
    for maze in f.read().split("\n\n"):
        parsed_maze = [list(line) for line in maze.splitlines()]
        rotated_maze = [list(line) for line in zip(*reversed(parsed_maze))]

        split_mazes.append([])
        current_maze = []

        for line in rotated_maze[1:]:
            if all(x == "#" for x in line):
                # completely box in #,
                # so dont have to worry about out of bound stuff
                box = ["#"] * len(current_maze[0])
                current_maze.append(box)
                current_maze.insert(0, box)
                split_mazes[-1].append(current_maze)
                current_maze = []
            else:
                current_maze.append(line)
    del maze  # pls stop linter


def solve_maze(maze: list[list[str]]) -> int:
    robot_coord = (len(maze[0]) - 2, 1)
    shelter_coord = (1, len(maze) - 2)
    # mazes are small so just use bfs for shortest path
    visited = set()
    todo = deque([(robot_coord, 0)])
    while len(todo) != 0:
        current_coord, current_depth = todo.popleft()
        if current_coord == shelter_coord:
            return current_depth
        if current_coord in visited:
            continue
        visited.add(current_coord)
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_coord = (current_coord[0] + dx, current_coord[1] + dy)
            if maze[new_coord[1]][new_coord[0]] == "#":
                continue
            todo.append((new_coord, current_depth + 1))

    raise RuntimeError("couldnt solve maze")


totals = 1
for reigon_mazes in split_mazes:
    reigon_total = 0
    for maze in reigon_mazes:
        reigon_total += solve_maze(maze)
    totals *= reigon_total
print(totals)
