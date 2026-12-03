from re import findall
from collections import Counter, defaultdict, deque
from itertools import combinations, pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, itemgetter, sub, mul

directions = (0, 1), (0, -1), (1, 0), (-1, 0)

with open("input") as f:
    s = f.read()

grid = {}
data = []
lines = s.splitlines()
height = len(lines)


for y, line in enumerate(lines):
    width = len(line)
    for x, c in enumerate(line):
        if c != '#':
            continue
        grid[x, y] = c

    # left, right = line.split(":")
    # left, right = line.split("=")

    words = line.split(" ")
    digits = tuple(map(int, findall(r"[+-]?\d+", line)))




result = 0
xs = sorted(set(map(itemgetter(0), grid)))
ys = sorted(set(map(itemgetter(1), grid)))



# print(len(grid))

print(len(xs), len(ys))

for x0, x1 in combinations(xs, 2):
    print(x0)
    for y0, y1 in combinations(ys, 2):
        if y1-y0 != x1-x0: continue
        a = x0, y0
        if a not in grid: continue
        b = x0, y1
        if b not in grid: continue
        c = x1, y0
        if c not in grid: continue
        d = x1, y1
        if d not in grid: continue
        result += 1

        print(x0, x1, y0, y1)
print("done")



print(result)
