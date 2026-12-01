from re import findall
from collections import deque, Counter
from itertools import pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, itemgetter, sub, mul

with open("input") as f:
    s = f.read()

grid = {}
data = {}


asdf = []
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
    asdf.extend(digits)




result = 0

(a, _), (b, _), (c, _) = sorted(Counter(asdf).items(), key=itemgetter(1))[:3]

print(a*b*c)







print(result)
