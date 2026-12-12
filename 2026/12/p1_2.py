from enum import Enum, IntEnum, auto
from functools import cache
from heapq import heappop, heappush
from re import findall, search
from collections import Counter, defaultdict, deque
from itertools import batched, combinations, pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

result = 0
data = []

# lines = s.splitlines()
# height = len(lines)
# for y, line in enumerate(lines):
#     width = len(line)
#     for x, c in enumerate(line):
#         grid[x, y] = c

#     # left, right = line.split(":")
#     # left, right = line.split("=")

#     words = line.split(" ")
#     digits = tuple(map(int, findall(r"[+-]?\d+", line)))


rooms = {}

directions = (0, 1), (0, -1), (1, 0), (-1, 0)
directions = (1, 0), (0, 1), (0, -1), (-1, 0)

for r in batched(s.split("\n\n"), 3):
    name = search(r"\"(\w)\"", r[0]).group(1)

    recursive_grid = {}
    actual_grid = {}

    starts = set()
    ends = set()

    height = len(r[1].splitlines())
    for y, line in enumerate(r[1].splitlines()):
        width = len(line)
        for x, c in enumerate(line):
            recursive_grid[x, y] = c
    for y, line in enumerate(r[2].splitlines()):
        width = len(line)
        for x, c in enumerate(line):
            actual_grid[x, y] = c
            if c == "." and x == 0:
                starts.add((x, y))
            elif c == "." and x == width-1:
                ends.add((x, y))

    rooms[name] = recursive_grid, actual_grid, starts, ends


assert width == height
half = width // 2
DOORS = NORTH, EAST, SOUTH, WEST = (half, 0), (width-1, half), (half, height-1), (0, half)


def bfs_mundane(start, end, room):
    left = deque([(0, start)])
    seen = set()
    while left:
        t, curr = left.pop()

        if rooms[room][1].get(curr, "@") != ".":
            continue

        if curr in seen: continue
        seen.add(curr)

        if curr == end:
            return t

        t += 1
        x, y = curr
        for dx, dy in directions:
            npos = x+dx, y+dy
            left.append((t, npos))

    return None


def bfs_expanded(start, end, expansions, room):
    left = [(0, (start, start))]
    seen = set()
    while left:
        t, state = heappop(left)
        curr, coming_from = state

        curr_room = rooms[room][0].get(curr, "@")
        if curr_room == "@":
            continue

        if state in seen: continue
        seen.add(state)

        if curr == coming_from == end:
            return t

        x, y = curr

        if coming_from == NORTH:
            left.append((t+1, ((x, y-1), SOUTH)))
        elif coming_from == EAST:
            left.append((t+1, ((x+1, y), WEST)))
        elif coming_from == SOUTH:
            left.append((t+1, ((x, y+1), NORTH)))
        elif coming_from == WEST:
            left.append((t+1, ((x-1, y), EAST)))
        else:
            raise ValueError

        connections = connections_from(expansions-1, curr_room)
        for new_direction, cost in connections[coming_from].items():
            heappush(left, (t+cost, (curr, new_direction)))

    return None


@cache
def connections_from(expansions, room):
    costs = defaultdict(dict)

    if not expansions:
        for s, t in combinations(DOORS, r=2):
            cost = bfs_mundane(s, t, room)
            if cost is not None:
                costs[s][t] = cost
                costs[t][s] = cost

        return costs

    for s, t in combinations(DOORS, r=2):
        cost = bfs_expanded(s, t, expansions, room)
        if cost is not None:
            costs[s][t] = cost
            costs[t][s] = cost

    return costs

for expansions in range(8+1+1):
    print(connections_from(expansions, "T"))
