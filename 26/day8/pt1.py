from pathlib import Path

with Path("input.txt").open() as f:
    lines = f.read().splitlines()
    _, current_password = lines[0].split()
    _, _, password_start = lines[1].split()
    password_start = int(password_start) - 1
    _, _, password_len = lines[2].split()
    password_len = int(password_len)

step = 1
while len(current_password) < password_start + password_len:
    n_letters = current_password[step - 1 : step - 1 + step]
    current_password += n_letters[::-1]
    step += 1

print(current_password[password_start : password_start + password_len])
