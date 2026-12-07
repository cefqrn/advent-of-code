from functools import cache
from re import findall
from collections import Counter, defaultdict, deque
from itertools import pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

result = 0
grid = {}
data = []


from typing import NamedTuple

class Vec2(NamedTuple):
    x: int
    y: int

    def __add__(self, other):
        x, y = other
        return Vec2(self.x + x, self.y + y)

    __radd__ = __add__

    def __fdiv__(self, other):
        return Vec2(self.x // other, self.y // other)

    def __sub__(self, other):
        x, y = other
        return Vec2(self.x - x, self.y - y)

    def __rmul__(self, f):
        return Vec2(f*self.x, f*self.y)


grid = {}

distances = {}
betweens = {}

all = set()
lines = s.splitlines()
height = len(lines)
for y, line in enumerate(lines):

    # left, right = line.split(":")
    # left, right = line.split("=")

    words = line.split(" ")
    digits = tuple(map(int, findall(r"[+-]?\d+", line)))


    match words:
        case p, "is", "at", coords:
            grid[p] = Vec2(*map(int, coords.split(",")))
            all.add(p)
        case p, "is", coords, "from", q:
            distances[p] = Vec2(*map(int, coords.split(","))), q
            all.add(p)
            all.add(q)
        case p, "is", "between", a, "and", b:
            betweens[p] = a, b
            all.add(p)
            all.add(a)
            all.add(b)
        case z:
            raise ValueError


# print(distances["SHOVEL"])

# seen = set()
# left = ["SHOVEL"]



# @cache
def find(p):
    if p in grid:
        return grid[p]

    if p in distances:
        offset, q = distances[p]
        # del distances[p]
        result = offset + find(q)
        grid[p] = result
        return result

    if p in betweens:
        a, b = betweens[p]
        # del betweens[p]
        x, y = (find(a) + find(b))
        result = Vec2(x//2, y//2)
        grid[p] = result
        return result

    raise ValueError


# print(*find("SHOVEL"), sep=",")

# print(*find("X"))


# print(betweens)
# print(distances)

# # left = [betwe]
# left = 

assert "X" in all




while True:
    print(len(grid), len(all))
#     # print(all - grid.keys())
    for p in all:
        try:
            k = find(p)
            grid[p] = k
        except ValueError:
            continue
        else:
            if p == "X":
                print(k)

        if p in distances:
            offset, q = distances[p]
            grid[q] = grid[p] - offset

        if p in betweens:
            a, b = betweens[p]
            try:
                k = find(a)
            except ValueError: ...
            else:
                grid[b] = k + (grid[p] - k) + (grid[p] - k)

            try:
                k = find(a)
            except ValueError: ...
            else:
                grid[a] = k + (grid[p] - k) + (grid[p] - k)

#     try:
#         k = find("X")
#     except ValueError:
#         continue
#     else:
#         print(k)


