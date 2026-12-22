from pathlib import Path

with Path("input.txt").open() as f:
    lines = f.read().splitlines()
    _, current_password = lines[0].split()
    _, _, password_start = lines[1].split()
    password_start = int(password_start) - 1 + 100_000_000_000_000
    _, _, password_len = lines[2].split()
    password_len = int(password_len)


def get_char(idx: int) -> str:
    pass


for i in range(password_start, password_start + password_len):
    print(get_char(i), end=None)
print()
