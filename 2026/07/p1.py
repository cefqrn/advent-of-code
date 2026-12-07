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


grid = {}

distances = {}
betweens = {}


lines = s.splitlines()
height = len(lines)
for y, line in enumerate(lines):
    width = len(line)
    for x, c in enumerate(line):
        grid[x, y] = c

    # left, right = line.split(":")
    # left, right = line.split("=")

    words = line.split(" ")
    digits = tuple(map(int, findall(r"[+-]?\d+", line)))


    match words:
        case p, "is", "at", coords:
            grid[p] = Vec2(*map(int, coords.split(",")))
        case p, "is", coords, "from", q:
            distances[p] = Vec2(*map(int, coords.split(","))), q
        case p, "is", "between", a, "and", b:
            betweens[p] = a, b
        case z:
            raise ValueError


# print(distances["SHOVEL"])

# seen = set()
# left = ["SHOVEL"]



@cache
def find(p):
    if p in grid:
        return grid[p]

    if p in distances:
        offset, q = distances[p]
        return offset + find(q)

    if p in betweens:
        a, b = betweens[p]
        x, y = (find(a) + find(b))
        return Vec2(x//2, y//2)

    raise ValueError


print(*find("SHOVEL"), sep=",")

print(*find("X"))






