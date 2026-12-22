from pathlib import Path

# location : (x, y) | (dx, dy, loc) | (loc1, loc2)
location_instructions = {}

with Path("input.txt").open() as f:
    for line in f.read().splitlines():
        split_line = line.split()
        if split_line[2] == "between":
            # (loc1, loc2)
            location_instructions[split_line[0]] = (split_line[3], split_line[5])
        elif "," in split_line[2]:
            offset = tuple(map(int, split_line[2].split(",")))
            location_instructions[split_line[0]] = (*offset, split_line[4])
        else:
            location_instructions[split_line[0]] = tuple(
                map(int, split_line[3].split(","))
            )


def define_location(location: str) -> tuple[int, int]:
    instruction = location_instructions[location]
    if len(instruction) == 3:
        loc = define_location(instruction[2])
        return (loc[0] + instruction[0], loc[1] + instruction[1])
    elif isinstance(instruction[0], str):
        loc1 = define_location(instruction[0])
        loc2 = define_location(instruction[1])
        return ((loc1[0] + loc2[0]) // 2, (loc1[1] + loc2[1]) // 2)
    else:
        return instruction


print(define_location("SHOVEL"))
