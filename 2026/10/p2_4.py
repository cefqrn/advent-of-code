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
    if i <= 1: continue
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

    pos_to_i = {pos: i for i, pos in enumerate(grid)}

    new_grid = {}
    heuristic_grid = {}
    for i, (pos, c) in enumerate(grid.items()):
        if c == "#":
            continue
        heuristic_grid[i] = c
        x, y = pos

        new_grid[i] = transitions = []
        for dx, dy in directions:
            npos = x+dx, y+dy
            if grid.get(npos, "#") == "#":
                transitions.append(i)
            else:
                transitions.append(pos_to_i[npos])
    grid = new_grid

    # print(new_grid)

    robots = list(map(pos_to_i.__getitem__, robots))
    robot_to_safe = {i: pos_to_i[safe] for i, safe in robot_to_safe.items()}

    def heuristic(robots):
        return max(map(heuristic_grid.__getitem__, robots))


    print(robot_to_safe)
    h = heuristic(robots)
    left = ([(h, 0, tuple(robots))])
    seen = defaultdict(lambda: inf)


    best = inf
    best_f = inf
    prev = 0
    while True:
        while left:
            f, t, curr = heappop(left)
            if t > prev:
                print(t)
                prev = t
            assert f >= t

            if f > best * len(robots):
                break

            for i, robot in enumerate(curr):
                if robot != robot_to_safe[i]:
                    break
            else:
                if t >= best:
                    continue
                print(t, f"{f/(best*len(robots)):.2%}", f, best*len(robots))
                best = t
                best_f = f
                break

            if t >= seen[curr]:
                continue
            seen[curr] = t


            t += 1
            for i, _ in enumerate(directions):
                new_robots = []
                for pos in curr:
                    npos = grid[pos][i]
                    new_robots.append(npos)

                nh = heuristic(new_robots)
                nf = t+nh

                if nh - heuristic(curr) >= len(curr):
                    continue

                heappush(left, (nf, t, tuple(new_robots)))
        else:
            if best == inf:
                raise ValueError

            break

    results.append(best)

    # break





print(results, prod(results))
