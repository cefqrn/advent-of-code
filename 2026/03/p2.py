from re import findall
from collections import Counter, defaultdict, deque
from itertools import combinations, pairwise, islice, product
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


for x, y in product(range(width), range(height)):
    print(x, y)
    for s in range(1, max(width, height)+1):
        for shift in range(s):
            # if (x, y) != (1, 0): continue
            # if shift != 1: continue
            # if s != 5: continue
            # print((x+shift, y) )
            # print((x+s, y+shift) )
            # print((x+s-shift, s) )
            # print((x, y+s-shift) )
            # print()
#             print(x, y, (x+shift, y),
# (x+s, y+shift),
# (x+s-shift, s),
# (x, y+s-shift),)
            if (x+shift, y) not in grid: continue
            if (x+s, y+shift) not in grid: continue
            if (x+s-shift, y+s) not in grid: continue
            if (x, y+s-shift) not in grid: continue
            result += 1


print(result)
