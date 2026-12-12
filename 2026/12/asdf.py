from collections import defaultdict, deque
from heapq import heappop, heappush
from math import inf


with open("predicted") as f:
    s = f.read()

grid = {}
starts = []
height = len(s.splitlines())
for y, line in enumerate(s.splitlines()):
    width = len(line)
    for x, c in enumerate(line):
        grid[x, y] = c
        if x == 0 and c == ".":
            starts.append((x, y))


print(starts)

left = [(width-1, 0, s, None) for s in starts]
directions = (0, 1), (0, -1), (1, 0), (-1, 0)

seen = defaultdict(lambda: (inf, None))
while left:
    _, t, pos, prev = heappop(left)

    x, y = pos

    if seen[pos] <= (t, prev): continue
    seen[pos] = (t, prev)

    if grid.get(pos, "#") == "#":
        continue

    if x == width - 1:
        print(t)
        break

    t += 1
    for dx, dy in directions:
        npos = nx, ny = x+dx, y+dy
        # f = (width-1) - nx
        f = 0
        heappush(left, (f, t, npos, pos))
else:
    raise ValueError


while prev is not None:
    grid[pos] = "o"
    pos, prev = prev, seen[prev][1]
grid[pos] = "S"

for y in range(height):
    line = ""
    for x in range(width):
        line += grid[x, y]
    print(line)
# grid[x, y]
