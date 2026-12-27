from pathlib import Path

with Path("input.txt").open() as f:
    mainboard = [list(line) for line in f.read().splitlines()]

updated = True
possible_traces = {
    (True, True, False, False): "L",
    (True, False, True, False): "|",
    (True, False, False, True): "J",
    (False, True, True, False): "F",
    (False, True, False, True): "-",
    (False, False, True, True): "7",
}

while updated:
    updated = False
    for y, line in enumerate(mainboard):
        for x, trace in enumerate(line):
            if trace != ".":
                continue

            # figure out if we can confirm a trace
            # N, E, S, W
            input: list[None | bool] | tuple[bool, ...] = [None, None, None, None]

            if 0 < y:
                if mainboard[y - 1][x] in ["|", "F", "7"]:
                    input[0] = True
                elif mainboard[y - 1][x] in ["#", "-", "L", "J"]:
                    input[0] = False
            else:
                input[0] = False
            if y < len(mainboard) - 1:
                if mainboard[y + 1][x] in ["|", "L", "J"]:
                    input[2] = True
                elif mainboard[y + 1][x] in ["#", "-", "F", "7"]:
                    input[2] = False
            else:
                input[2] = False
            if 0 < x:
                if mainboard[y][x - 1] in ["-", "F", "L"]:
                    input[3] = True
                elif mainboard[y][x - 1] in ["#", "|", "J", "7"]:
                    input[3] = False
            else:
                input[3] = False
            if x < len(line) - 1:
                if mainboard[y][x + 1] in ["-", "7", "J"]:
                    input[1] = True
                elif mainboard[y][x + 1] in ["#", "|", "F", "L"]:
                    input[1] = False
            else:
                input[1] = False

            num_unkown = input.count(None)
            num_true = input.count(True)
            num_false = input.count(False)

            can_work_out = False
            if num_true == 2:
                input = tuple(map(bool, input))
                can_work_out = True
            elif num_false == 2 or (num_true + num_unkown) == 2:
                input = tuple([(x if isinstance(x, bool) else True) for x in input])
                can_work_out = True

            if not can_work_out:
                continue

            mainboard[y][x] = possible_traces[input]
            updated = True

microseconds = 0
times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

for y, line in enumerate(mainboard):
    for x, trace in enumerate(line):
        if trace in times:
            microseconds += times[trace] * (1 + x * 1000 + y)
print(microseconds)
