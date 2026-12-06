from re import findall
from collections import Counter, defaultdict, deque
from itertools import count, pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()


result = 0
grid = defaultdict(set)
data = []

lines = s.splitlines()
height = len(lines)
for y, line in enumerate(lines):
    width = len(line)
    # for x, c in enumerate(line):
    #     grid[x, y] = c

    # left, right = line.split(":")
    # left, right = line.split("=")

    # a, b = line.split("-")
    a, *b = tuple(map(int, findall(r"\d+", line)))

    for x in b:
        grid[a].add(x)
        grid[x].add(a)

# from statistics import median






# for _ in range(1000):
for i in count():
    to_remove = []
    for k, v in grid.items():
        if len(v) < 4:
            to_remove.append((k))

    # print(to_remove)
    if len(to_remove) == 1:
        print(i, to_remove)
        break

    for k in to_remove:
        for other in grid[k]:
            grid[other].remove(k)
        grid.pop(k)



# print(grid)

# print(result)
