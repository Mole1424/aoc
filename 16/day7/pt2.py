from pathlib import Path

with Path("input.txt").open() as f:
    ips = f.read().splitlines()

num_ssl = 0
for ip in ips:
    support_ssl = False
    in_square = False
    i = 0
    abas = []
    babs = []
    while i < len(ip):
        segment = ip[i : i + 2]
        if len(segment) < 4:
            break

        # handle square breackets
        if "[" in segment:
            in_square = True
            i += segment.index("[") + 1
            continue
        if "]" in segment:
            in_square = False
            i += segment.index("]") + 1
            continue

        # handle ABBA
        abba = (
            segment[0] == segment[3]
            and segment[1] == segment[2]
            and segment[0] != segment[1]
        )
        if abba and in_square:
            support_ssl = False
            break
        elif abba:
            support_ssl = True
            if "[" not in ip[i + 4 :]:
                break
        i += 1

    if support_ssl:
        num_ssl += 1

print(num_ssl)
