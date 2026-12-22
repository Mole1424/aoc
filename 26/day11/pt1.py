from pathlib import Path

with Path("input.txt").open() as f:
    instructions = [
        list(instruction[6:].split()) for instruction in f.read().splitlines()
    ]

acc = 2026

for instruction in instructions:
    if len(instruction) != 3 and (
        (instruction[5] == "<" and acc >= int(instruction[6]))
        or (instruction[5] == ">" and acc <= int(instruction[6]))
    ):
        continue

    if instruction[1] == "+":
        acc += int(instruction[2])
    else:
        acc = int(instruction[0]) - acc

print(acc)
