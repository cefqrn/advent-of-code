from copy import deepcopy
from re import findall
from collections import Counter, defaultdict, deque
from itertools import combinations, count, pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()


result = 0
grid = defaultdict(set)
data = []

lines = s.splitlines()
height = len(lines)
for y, line in enumerate(lines):
    width = len(line)
    # for x, c in enumerate(line):
    #     grid[x, y] = c

    # left, right = line.split(":")
    # left, right = line.split("=")

    # a, b = line.split("-")
    a, *b = tuple(map(int, findall(r"\d+", line)))

    for x in b:
        grid[a].add(x)
        grid[x].add(a)

# from statistics import median






# for _ in range(1000):


# initial_grid = deepcopy(grid)

# for i in count():
#     to_remove = []
#     for k, v in grid.items():
#         if len(v) == 4:
#             to_remove.append((k))

#     if len(to_remove) == 1:
#         center, = to_remove
#         break

#     for k in to_remove:
#         for other in grid[k]:
#             grid[other].remove(k)
#         grid.pop(k)


# print(initial_grid)

# print(grid)

# print(result)


id_to_coordinate = {1: (47, 30)}
coordinate_to_id = {(47, 30): 1}

directions = (0, 1), (0, -1), (1, 0), (-1, 0)
corners_free = (1, 1), (1, -1), (-1, 1), (-1, -1)


x, y = 47, 30

curr = 47, 30

directions_free = []
for direction in corners_free:
    dx, dy = direction
    npos = nx, ny = x+dx, y+dy

    if npos in coordinate_to_id: continue
    directions_free.append(direction)

print(directions_free)


i = 1
x, y = curr
for a, b in combinations(grid[i], r=2):
    if a in id_to_coordinate: continue
    if b in id_to_coordinate: continue

    intersection = grid[a] & grid[b]
    intersection -= {i}
    if not intersection:
        continue

    ddirections_free.pop()

    break