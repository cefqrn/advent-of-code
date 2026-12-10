from math import prod
from re import findall
from collections import Counter, defaultdict, deque
from itertools import pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

result = 0
data = []

lines = s.splitlines()
for region in s.split("\n\n"):
    grid = {}
    height = len(lines)
    robots = set()
    safes = set()
    for y, line in enumerate(region.splitlines()):
        width = len(line)
        for x, c in enumerate(line):
            if c == "#":
                grid[x, y] = c
            if c == "@":
                robots.add((x, y))
            if c == "S":
                safes.add((x, y))

    data.append((grid, robots, safes))

directions = (0, 1), (1, 0), (0, -1), (-1, 0)

results = []

for g in data:
    result = 0
    grid, robots, safes = g
    print(robots)
    for robot in robots:
        left = deque([(0, robot)])
        seen = set()
        while left:
            t, curr = left.popleft()
            if curr in grid:
                continue

            if curr in safes:
                print(t)
                result += t
                break

            if curr in seen:
                continue
            seen.add(curr)

            x,y = curr
            for dx, dy in directions:
                npos = x+dx, y+dy
                left.append((t+1, npos))
        else:
            raise ValueError
    print("aaaa", result)

    results.append(result)


    # print(g)









print(results, prod(results))
