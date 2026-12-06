from itertools import product
from math import floor
from pathlib import Path

with Path("input.txt").open() as f:
    buttons = [button[1:-1] for button in f.read().strip().split()]


def apply_button(current_num: int, button: str) -> int:
    if len(button) == 1:
        return current_num * 10 + int(button)
    if button.startswith("*"):
        return current_num * int(button[1])
    if button.startswith("/"):
        return floor(current_num / int(button[1]))
    if "->" in button:
        return int(str(current_num).replace(button[0], button[3]))
    if button == "oct":
        return int(oct(current_num)[2:])
    str_current_num = str(current_num)
    if len(str_current_num) == 1:
        return 0
    return int(str_current_num[:-1])


found = set()

for combination in product(buttons, repeat=3):
    current_num = 0
    for i, button in enumerate(combination):
        current_num = apply_button(current_num, button)
        found.add(current_num)


print(sum(found))
