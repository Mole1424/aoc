from collections import deque
from math import isqrt
from pathlib import Path

graph: dict[int, set[int]] = {}

with Path("input.txt").open() as f:
    for line in f.read().splitlines():
        node_id, edges = line.split("-")
        node_id = int(node_id)
        edges = list(map(int, edges.split(",")))
        graph.setdefault(node_id, set()).update(edges)
        for edge in edges:
            graph.setdefault(edge, set()).add(node_id)

# calculate grid
side = isqrt(len(graph))
grid = [[0 for _ in range(side)] for _ in range(side)]

# bfs out to position the rest of the grid
# start in random corner
visited = set()
todo = deque()
current_node = next(node for node, edges in graph.items() if len(edges) == 2)
grid[0][0] = current_node
todo.append(current_node)

while len(todo) > 0:
    current_node = todo.pop()
    if current_node in visited:
        continue
    neighbours = graph[current_node]
    for neighbour in neighbours:
        if neighbour in visited:
            continue


known_coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

# position grid
