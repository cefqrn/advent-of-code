from copy import deepcopy
from re import findall
from collections import Counter, defaultdict, deque
from itertools import batched, combinations, count, pairwise, islice, product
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





initial_grid = deepcopy(grid)

rings = []

for i in count():
    to_remove = []
    for k, v in grid.items():
        if len(v) < 4:
            to_remove.append((k))

    if len(to_remove) == 1:
        center, = to_remove
        break

    for k in to_remove:
        for other in grid[k]:
            grid[other].remove(k)
        grid.pop(k)

    rings.append(to_remove)


# print(rings)

directions = (0, 1), (0, -1), (1, 0), (-1, 0)
coordinates = {center: (0, 0)}


previous_ring = [center]
all_rings = [previous_ring]
for mid_length, ring in zip(count(1, 2), rings[::-1]):
    rest = set(ring)

    curr = rest.pop()
    order = [curr]
    while rest:
        for neighbor in initial_grid[curr]:
            if neighbor in rest:
                break
        else:
            raise ValueError

        curr = neighbor
        rest.remove(neighbor)
        order.append(curr)

    possible = []
    for k in order:
        if previous_ring[0] in initial_grid[k]:  # top left coordinate of previous ring
            possible.append(k)

    # finding a corner
    for a, b in combinations(possible, r=2):
        intersection = initial_grid[a] & initial_grid[b]
        if len(intersection) != 2:  # connected across
            continue

        corner, = intersection - {previous_ring[0]}

        i = order.index(corner)

        # try wrapping
        new_order = order[i:] + order[:i]
        if not mid_length-1:  # no need to check if first ring
            break

        for a, b in zip(batched(new_order, mid_length+1), batched(previous_ring, mid_length-1)):
            print(a, b)
            for x, y in zip(a[1:-1], b, strict=True):
                if y not in initial_grid[x]:
                    break
            else:
                continue

            break
        else:
            print("GOOOD1")
            break

        # try the other way
        new_order = new_order[::-1]
        new_order = new_order[-1:] + new_order[:-1]

        for a, b in zip(batched(new_order, mid_length+1), batched(previous_ring, mid_length-1)):
            for x, y in zip(a[1:-1], b, strict=True):
                if y not in initial_grid[x]:
                    break
            else:
                continue

            break
        else:
            print("GOOOD2")
            break
    else:
        raise ValueError

    previous_ring = new_order
    all_rings.append(new_order)


# all rings are aligned, now have a diagonal shooting up and to the left


# wrap around and write coordinates
directions = (1, 0), (0, 1), (-1, 0), (0, -1)
coordinates = {}
for i, ring in enumerate(all_rings):
    curr = (-i, -i)
    coordinates[ring[0]] = curr

    mid_length = 2*i
    if not mid_length: continue  # first row is fine

    for (dx, dy), side in zip(directions, batched(ring, mid_length)):
        for node in side:
            x, y = curr
            coordinates[node] = curr
            curr = x+dx, y+dy

    assert curr == (-i, -i)



assert len(coordinates.values()) == len(set(coordinates.values()))


def vector_diff(a, b):
    return tuple(map(sub, a, b))
def vector_add(a, b):
    return tuple(map(add, a, b))

print(coordinates[1], coordinates[2], coordinates[3])
u = vector_diff(coordinates[1], (47, 30))
v = vector_diff(coordinates[2], (29, 59))
w = vector_diff(coordinates[3], (56, 35))
print(u, v, w)



# likely just translation + rotation, so no scaling
"""
[ a b dx ]
[ c d dy ]
[ 0 0 1  ]
"""
# oh just brute force it lmao
# bring 1 to the origin then try a bunch of rotations



coordinate_to_id = {v: k for k, v in coordinates.items()}

directions = (1, 0), (0, 1), (-1, 0), (0, -1)
new_grid = {}

adjacent = defaultdict(set)
for k, (x, y) in coordinates.items():
    for dx, dy in directions:
        npos = x+dx, y+dy
        if npos in coordinate_to_id:
            adjacent[k].add(coordinate_to_id[npos])

# print(all_rings[:2])


for k in adjacent:
    if adjacent[k] == initial_grid[k]:
        continue
    print(k, adjacent[k], initial_grid[k])


# print(adjacent)

assert adjacent == initial_grid












# center
dx, dy = coordinates[1]
coordinates = {k: (x-dx, y-dy) for k, (x, y) in coordinates.items()}




# print(coordinates)


for a, b, c, d in product((-1, 0, 1), repeat=4):
    new_coordinates = {k: (x*a + y*b + 47, x*c + y*d + 30) for k, (x, y) in coordinates.items()}

    assert new_coordinates[1] == (47, 30)
    # print(new_coordinates[2], new_coordinates[3])
    if new_coordinates[2] == (29, 59) and new_coordinates[3] == (56, 35):
        print("ANSWER IS %d,%d" % new_coordinates[2026])
