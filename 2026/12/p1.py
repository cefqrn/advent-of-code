from re import findall, search
from collections import Counter, defaultdict, deque
from itertools import batched, pairwise, islice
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


expansions = 8
# actual_width = width ** (expansions+1+1)
# minimum_traversed = actual_width - 1
# print(actual_width)
# print(minimum_traversed)
# # print(19472200)

def at_pos(x, y):
    coordinates = []
    for _ in range(expansions+1):
        x, rx = divmod(x, width)
        y, ry = divmod(y, height)
        coordinates.append((rx, ry))

    if x or y:
        return "x"

    curr = "T"
    for pos in coordinates[1:][::-1]:
        curr = rooms[curr][0][pos]

        # curr = rooms[curr][0][rx, ry]
    pos = coordinates[0]
    # print(pos)

    return rooms[curr][1][pos]



# print(at_pos(0, 0))

expansions = 1

k = 10**8
for y in range(width**(expansions+1)):
    line = ""
    for x in range(width**(expansions+1)):
        line += at_pos(x, y)
    print(line)


# def ltr_cost(room, depth)



# store coordinates for each scale



# A* bottom up + recursive backtracking
# start in any room, then get the fastest way right
# then check if it's possible







# for name, room in rooms.items():
#     recursive_grid, actual_grid, starts, ends = room

#     assert width == height

#     half = width // 2
#     exits = north, east, south, west = (half, 0), (width-1, half), (half, height-1), (0, half)

#     for exit in exits:

#     # left = deque([(0, s) for s in starts])
#     # while left:
#     #     left

# # def dist_from(a, b, expansion_level):



# 


# print(19472200 / actual_width)


# print(19472200)

# print(rooms)

# for room in room

# print(rooms)



# print(result)
