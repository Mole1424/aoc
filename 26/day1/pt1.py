from pathlib import Path

with Path("input.txt").open() as f:
    ids = [int(id) for id in f.read().splitlines()]

ordered_by_count = sorted(ids, key=lambda x: (-ids.count(x), x))
ordered_unique = list(dict.fromkeys(ordered_by_count))
print(ordered_unique[0] * ordered_unique[1] * ordered_unique[2])
