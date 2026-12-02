from re import findall
from collections import Counter, defaultdict, deque
from itertools import pairwise, islice, permutations
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

grid = {}
data = {}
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


best = 0
for rearrangement in permutations("012345"):
    translation = str.maketrans("roygbv", "".join(rearrangement))

    data = "roygbv"*1000

    data = data.translate(translation)

    result = 0

    i = 0
    for c in sorted(s.strip().translate(translation)):
        i = data.find(c, i+1)
    print(i)
    best = max(best, i)
print(best)



# print(i)


# print(result)
