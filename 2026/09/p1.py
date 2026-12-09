from functools import partial
from re import findall
from collections import Counter, defaultdict, deque
from itertools import pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

result = 0
grid = {}

missing = set()

lines = s.splitlines()
height = len(lines)
for y, line in enumerate(lines):
    width = len(line)
    for x, c in enumerate(line):
        grid[x, y] = c
        if c == ".":
            missing.add((x, y))


connections = {}
connection_counts = defaultdict(int)

at_exactly_2 = set()

directions = (0, 1), (0, -1), (1, 0), (-1, 0)
def evaluate(pos):
    if grid.get(pos, "#") != ".":
        return

    if pos in connections:
        print("reevaluating", pos)
    connections[pos] = set()

    x, y = pos
    for dx, dy in directions:
        npos = x+dx, y+dy

        neighbor = grid.get(npos, "#")
        if neighbor == "#": continue
        if dx < 0:
            if neighbor in "|7J": continue
            connections[pos].add(npos)
            continue
        if dx > 0:
            if neighbor in "|FL": continue
            connections[pos].add(npos)
            continue
        if dy < 0:
            if neighbor in "-LJ": continue
            connections[pos].add(npos)
            continue
        if dy > 0:
            if neighbor in "-F7": continue
            connections[pos].add(npos)
            continue

        raise ValueError

    fixed = sum(grid[p] in "F7LJ|-" for p in connections[pos])
    # print(f"{fixed = }")
    if fixed == 2:
        connections[pos] = {p for p in connections[pos] if grid[p] != "."}

    connection_counts[pos] = count = len(connections[pos])
    assert count >= 2

    # for y in range(height):
    #     row = ""
    #     for x in range(width):
    #         if (x, y) == pos:
    #             row += "@"
    #         else:
    #             row += grid[x, y]
    #     print(row)

    # print(pos, connections[pos])
    # print()

    if count == 2:
        at_exactly_2.add(pos)

for pos, c in grid.items():
    if c != ".": continue
    evaluate(pos)

def vector_sub(a, b):
    return tuple(map(sub, a, b))

while at_exactly_2:
    x, y = curr = at_exactly_2.pop()
    l = sorted(connections[curr])

    def set_to(c):
        grid[curr] = c
        for dx, dy in directions:
            npos = x+dx, y+dy
            evaluate(npos)

    match sorted(map(partial(vector_sub, curr), l)):
        case (-1, 0), (1, 0): set_to("-")
        case (-1, 0), (0, 1): set_to("L")
        case (-1, 0), (0, -1): set_to("F")
        case (0, -1), (0, 1): set_to("|")
        case (0, 1), (1, 0): set_to("J")
        case (0, -1), (1, 0): set_to("7")

        case z:
            print(z)
            raise ValueError


# print(grid)


lookup = dict(zip("|-F7LJ", (2, 3, 5, 7, 11, 13), strict=True))
for y in range(height):
    row = ""
    for x in range(width):
        multiplier = 1 + y + 1000*x
        curr = grid[x, y]
        result += multiplier * lookup.get(curr, 0)
        # print(lookup.get(curr, 0), multiplier, y, x)

        row += grid[x, y]
    print(row)

print(result)
