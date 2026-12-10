from heapq import heappop, heappush
from math import inf, prod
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
    robots = []
    safes = set()
    for y, line in enumerate(region.splitlines()):
        width = len(line)
        for x, c in enumerate(line):
            if c == "#":
                grid[x, y] = c
            if c == "@":
                robots.append((x, y))
            if c == "S":
                safes.add((x, y))

    data.append((grid, robots, safes))

directions = (0, 1), (1, 0), (0, -1), (-1, 0)

results = []


for i, g in enumerate(data):
    result = 0
    grid, robots, safes = g

    robot_to_safe = {}

    for robot_id, robot in enumerate(robots):
        left = deque([(0, robot)])
        seen = set()
        while left:
            t, curr = left.popleft()
            if curr in grid:
                continue

            if curr in safes:
                robot_to_safe[robot_id] = curr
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

    def heuristic(robots):
        return sum(map(grid.__getitem__, robots))


    for s in safes:
        left = deque([(0, s)])
        while left:
            t, curr = left.popleft()
            if curr in grid: continue
            grid[curr] = t

            x, y = curr
            for dx, dy in directions:
                npos = x+dx, y+dy
                left.append((t+1, npos))


    # results.append(result)


    print(robot_to_safe)
    best = inf
    best_f = inf
    h = heuristic(robots)
    left = ([(h, h, 0, tuple(robots))])
    seen = defaultdict(lambda: inf)
    while True:
        while left:
            f, h, t, curr = heappop(left)
            if f > best * len(robots):
                break

            for i, robot in enumerate(curr):
                if robot != robot_to_safe[i]:
                    break
            else:
                if t >= best:
                    continue
                best = t
                best_f = f
                print(t)
                break

            if t >= seen[curr]:
                continue
            seen[curr] = t


            t += 1
            for dx, dy in directions:
                new_robots = []
                moved = False
                for pos in curr:
                    x, y = pos
                    npos = x+dx, y+dy
                    if grid[npos] == "#":
                        npos = pos
                    else:
                        moved = True
                    new_robots.append(npos)
                if not moved:
                    continue

                nh = heuristic(new_robots)
                nf = t+nh
                if nh - h >= len(new_robots):
                    continue
                heappush(left, (nh, nh, t, tuple(new_robots)))
        else:
            if best == inf:
                raise ValueError

            break

    results.append(best)

    # break





print(results, prod(results))
