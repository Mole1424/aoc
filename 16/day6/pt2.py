from pathlib import Path

with Path("input.txt").open() as f:
    messages = f.read().splitlines()

# transpose list
messages = list(map(list, zip(*messages)))

print("".join([min(set(message), key=message.count) for message in messages]))
