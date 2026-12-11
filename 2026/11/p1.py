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

lines = s.splitlines()
height = len(lines)

acc = 2026
for y, line in enumerate(lines):
    width = len(line)
    for x, c in enumerate(line):
        grid[x, y] = c

    # left, right = line.split(":")
    # left, right = line.split("=")

    words = line.split(" ")


    if "if" in line:
        a, b = line.split(" if ")
        line = "if "+b + ":" + a
    digits = tuple(map(int, findall(r"[+-]?\d+", line)))

    exec(line)




print(acc)






print(result)
