import heapq
import math
from collections import deque
from functools import cache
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


def get_maze_heuristics(maze: list[list[str]]) -> dict[tuple[int, int], int]:
    shelter_coord = (1, len(maze) - 2)
    maze_heuristics = {shelter_coord: 0}
    todo = deque([shelter_coord])
    while len(todo) != 0:
        current_coord = todo.popleft()
        current_depth = maze_heuristics[current_coord]
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_coord = (current_coord[0] + dx, current_coord[1] + dy)
            if new_coord in maze_heuristics:
                continue
            if maze[new_coord[1]][new_coord[0]] == "#":
                continue
            maze_heuristics[new_coord] = current_depth + 1
            todo.append(new_coord)
    return maze_heuristics


def solve_mazes(mazes: list[list[list[str]]]) -> int:
    robot_coords = ((len(mazes[0][0]) - 2, 1),) * len(mazes)
    shelter_coords = ((1, len(mazes[0]) - 2),) * len(mazes)

    heuristic_mazes = [get_maze_heuristics(maze) for maze in mazes]

    @cache
    def heuristic(coords: tuple[tuple[int, int], ...]) -> int:
        return max(heuristic_mazes[i][coord] for i, coord in enumerate(coords))

    # A*
    g_score = {robot_coords: 0}
    open_set = []
    heapq.heappush(open_set, (heuristic(robot_coords), robot_coords, 0))

    while len(open_set) != 0:
        _, current_coords, num_moves = heapq.heappop(open_set)
        if current_coords == shelter_coords:
            return num_moves
        if num_moves != g_score[current_coords]:
            # slight optimisation to remove stale branches
            continue

        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_coords = []
            for i in range(len(mazes)):
                new_coord = (current_coords[i][0] + dx, current_coords[i][1] + dy)
                if mazes[i][new_coord[1]][new_coord[0]] == "#":
                    new_coords.append((current_coords[i][0], current_coords[i][1]))
                else:
                    new_coords.append(new_coord)
            new_coords = tuple(new_coords)

            if new_coords == current_coords:
                continue

            tentative_g_score = g_score[current_coords] + 1
            if tentative_g_score < g_score.get(new_coords, math.inf):
                g_score[new_coords] = tentative_g_score
                heapq.heappush(
                    open_set,
                    (
                        tentative_g_score + heuristic(new_coords),
                        new_coords,
                        num_moves + 1,
                    ),
                )

    raise RuntimeError("couldnt solve mazes")


totals = 1
for reigon_mazes in split_mazes:
    solution = solve_mazes(reigon_mazes)
    print(solution)
    totals *= solution
print(totals)
