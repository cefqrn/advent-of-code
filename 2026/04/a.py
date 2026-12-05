from re import findall
from collections import Counter, defaultdict, deque
from itertools import combinations, pairwise, islice, product
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, itemgetter, sub, mul

directions = (0, 1), (0, -1), (1, 0), (-1, 0)

with open("input") as f:
    s = f.read().split()

s = "".join(s)
print(repr(s))

line = s

result = 0
grid = {}
data = []

# lines = s.splitlines()
# height = len(lines)

# for y, line in enumerate(lines):
for _ in 1,:
    width = len(line)
    for x, c in enumerate(line):
        if c != '#':
            continue
        grid[x, y] = c

    line = s

    # left, right = line.split(":")
    # left, right = line.split("=")

    # words = line.split(" ")
    # digits = tuple(map(int, findall(r"[+-]?\d+", line)))

    # line.count("?")
    # product("roygbv", repeat=)

    positions = [[] for _ in range(len(line))]
    start = 0
    for i, c in enumerate(line):
        print(i)
        # positions[]
        for j, p in enumerate(positions[start:], start+1):
            if p is None:
                continue
            coord = i % j
            if len(p) <= coord:
                p.append(c)
                continue

            if p[coord] == "?":
                p[coord] = c
            elif c == "?":
                ...
            elif p[coord] == c:
                ...
            else:
                positions[j-1] = None
                if j == start+1:
                    start += 1

    for i, p in enumerate(positions, 1):
        if p is not None:
            result += i
            break
    else:
        raise ValueError

    break

    # print(positions)

            # p[i % j]
            # p[i]

    # for 












print(result)
