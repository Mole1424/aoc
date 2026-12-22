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

# recursivly remove corners with < 4 edges until 1 remains
while len(graph) != 1:
    nodes_to_delete = [node_id for node_id, edges in graph.items() if len(edges) < 4]
    for node_id in nodes_to_delete:
        for neighbour in graph[node_id]:
            graph[neighbour].remove(node_id)

        del graph[node_id]

print(graph)
