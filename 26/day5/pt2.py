from collections import deque
from itertools import product
from math import floor
from pathlib import Path

with Path("input.txt").open() as f:
    buttons = [button[1:-1] for button in f.read().strip().split()]


def apply_button(current_num: int, button: str) -> int:
    return_num = 0
    if len(button) == 1:
        return_num = current_num * 10 + int(button)
    if button.startswith("*"):
        return_num = current_num * int(button[1])
    if button.startswith("/"):
        return_num = floor(current_num / int(button[1]))
    if "->" in button:
        return_num = int(str(current_num).replace(button[0], button[3]))
    if button == "oct":
        return_num = int(oct(current_num)[2:])
    if button == "bksp":
        str_current_num = str(current_num)
        if len(str_current_num) != 1:
            return_num = int(str_current_num[:-1])

    if len(str(return_num)) > 4:
        return current_num
    else:
        return return_num


found = set()
todo = deque([0])

while len(todo) != 0:
    current_num = todo.pop()

    found.add(current_num)
    for button in buttons:
        result = apply_button(current_num, button)
        if result not in found:
            todo.append(result)

print(sum(found))
