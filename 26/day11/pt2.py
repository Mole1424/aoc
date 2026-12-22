from pathlib import Path

with Path("input.txt").open() as f:
    instructions = [
        list(instruction[6:].split()) for instruction in f.read().splitlines()
    ]
    instructions.reverse()

possible_accs = {2026}

for i, instruction in enumerate(instructions):
    new_accs = set()
    for acc in possible_accs:
        possible_acc = (
            acc - int(instruction[2])
            if instruction[1] == "+"
            else int(instruction[0]) - acc
        )

        if len(instruction) == 3:
            # if no if, simple
            new_accs.add(possible_acc)
            continue

        comparison = int(instruction[6])
        if instruction[5] == "<":
            if acc >= comparison:
                # desired solution fails comparison check,
                # so is not modifed so is valid next solution
                new_accs.add(acc)
            if possible_acc < comparison:
                # possible change passes comparision check, so valud
                new_accs.add(possible_acc)
        if instruction[5] == ">":
            if acc <= comparison:
                new_accs.add(acc)
            if possible_acc > comparison:
                new_accs.add(possible_acc)

    possible_accs = new_accs
    print(f"{i} / {len(instructions)}")

print(len(possible_accs))
