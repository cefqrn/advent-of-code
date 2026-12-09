from functools import partial
from math import prod
from re import findall
from collections import Counter, defaultdict, deque
from itertools import pairwise, islice, product
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

result = 0
grid = {}

lines = s.splitlines()
height = len(lines)
for y, line in enumerate(lines):
    width = len(line)
    for x, c in enumerate(line):
        grid[x, y] = c

connections = {}
connection_counts = defaultdict(int)

at_exactly_2 = set()

directions = (0, 1), (0, -1), (1, 0), (-1, 0)
def evaluate(pos):
    if grid.get(pos, "#") != ".":
        return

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
    if fixed == 2:
        connections[pos] = {p for p in connections[pos] if grid[p] != "."}

    connection_counts[pos] = count = len(connections[pos])
    assert count >= 2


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











def connected_to(pos):
    left = [pos]
    seen = set()
    while left:
        x, y = pos = left.pop()
        if grid.get(pos) != ".":
            continue
        if pos in seen: continue
        seen.add(pos)
        for dx, dy in directions:
            npos = x+dx, y+dy
            left.append(npos)
    return seen




groups = []
seen = set()



for y in range(height):
    for x in range(width):
        if grid[x, y] != ".": continue
        if (x, y) in seen: continue
        group = connected_to((x, y))
        assert group
        groups.append(group)
        seen.update(group)




print(len(groups))
print(*map(len, groups))





# group by group recursive backtracking
# for each point, figure out what's plausible
# then brute force?


def get_connected(pos):
    result = set()

    x, y = pos
    for dx, dy in directions:
        npos = x+dx, y+dy

        neighbor = grid.get(npos, "#")
        if neighbor == "#": continue
        if dx < 0:
            if neighbor in "|7J": continue
            result.add(npos)
            continue
        if dx > 0:
            if neighbor in "|FL": continue
            result.add(npos)
            continue
        if dy < 0:
            if neighbor in "-LJ": continue
            result.add(npos)
            continue
        if dy > 0:
            if neighbor in "-F7": continue
            result.add(npos)
            continue

    return result

    # fixed = sum(grid[p] in "F7LJ|-" for p in connections[pos])
    # if fixed == 2:
    #     connections[pos] = {p for p in connections[pos] if grid[p] != "."}




def is_consistent(group):
    # for p in group:
    #     assert grid[p] in "-LF|J7"
    #     for neighbor in connections[p]:
    #         actual = grid[neighbor]
    #         match vector_sub(p, neighbor):
    #             case (-1,  0): expected = "-7J"
    #             case ( 1,  0): expected = "-LF"
    #             case ( 0, -1): expected = "|7F"
    #             case ( 0,  1): expected = "|JL"
    #             case _: raise ValueError
    #         if actual not in expected:
    #             return False


    if is_last_group:
        p = next(iter(group))
        left = [(p, None)]
        seen = set()
        while left:
            assert len(left) == 1
            curr, prev = left.pop()
            assert curr != prev
            if curr in seen:
                # for y in range(height):
                #     row = ""
                #     for x in range(width):
                #         row += grid[x, y]
                #     print(row)
                # print(p, len(seen), width * height - sum(grid[x] == "#" for x in grid))
                return len(seen) == width * height - sum(grid[x] == "#" for x in grid)
            seen.add(curr)
            for neighbor in get_connected(curr):
                assert grid[neighbor] != "."
                if neighbor == prev: continue
                left.append((neighbor, curr))
                break
        else:
            return False

    for p in group:
        left = [(p, None)]
        seen = set()
        while left:
            curr, prev = left.pop()
            assert curr != prev
            if curr in seen:
                return False
            seen.add(curr)
            for neighbor in get_connected(curr):
                if grid[neighbor] == ".": continue
                if neighbor == prev: continue
                left.append((neighbor, curr))


    return True


def try_solve(initial_group, group):
    if not group:
        if is_consistent(initial_group):
            yield ()
        return

    curr = group[0]
    rest = group[1:]

    x, y = curr

    possible = set("-LF|J7")
    if grid.get((x+1, y), "#") in "-7J": possible.intersection_update("-LF")
    elif grid.get((x+1, y), "#") == ".": ...
    else: possible.difference_update("-LF")
    if grid.get((x-1, y), "#") in "-LF": possible.intersection_update("-J7")
    elif grid.get((x-1, y), "#") == ".": ...
    else: possible.difference_update("-J7")
    if grid.get((x, y+1), "#") in "|JL": possible.intersection_update("|F7")
    elif grid.get((x, y+1), "#") == ".": ...
    else: possible.difference_update("|F7")
    if grid.get((x, y-1), "#") in "|F7": possible.intersection_update("|JL")
    elif grid.get((x, y-1), "#") == ".": ...
    else: possible.difference_update("|JL")

    # print(curr, possible)

    for k in possible:
        grid[curr] = k
        # print(curr, k)
        for solution in try_solve(initial_group, rest):
            yield k, *solution
        grid[curr] = "."

    # print("BACKTRACK")


# print(groups)

groups_left = sorted(groups, key=len)
while groups_left:
    new_groups = []
    all_solutions = []
    is_last_group = len(groups_left) == 1
    for i, group in enumerate(groups_left):
        print(f"{i}/{len(groups_left)}", f"{i/len(groups_left):6.2%}", len(group))
        ordered_group = sorted(group, key=lambda x: len(get_connected(x)))

        solutions = list(try_solve(group, ordered_group))
        assert solutions

        # print(solutions)

        if len(solutions) > 1:
            new_groups.append(ordered_group)
            all_solutions.append(solutions)
            continue
        # else:
        #     new_groups.append(ordered_group)
        #     all_solutions.append(solutions)
        #     continue

        # print("PLACED")

        solution, = solutions
        for pos, assigned in zip(ordered_group, solution):
            grid[pos] = assigned

        new_groups.extend(groups_left[i+1:])

        break

    if groups_left == new_groups:
        print(f"{len(groups_left)} unforced groups left, brute forcing")
        print(prod(map(len, all_solutions)), "possibilities")
        for possibility in product(*all_solutions):
            for i, (group, solution) in enumerate(zip(groups_left, possibility, strict=True)):
                for pos, assigned in zip(group, solution):
                    grid[pos] = assigned

                is_last_group = i == len(groups_left) - 1

                print(grid)

                if not is_consistent(group):
                    print("NOT consistent")
                    break
            else:
                print("all consistent")
                break

            for group in groups_left:
                for p in group:
                    grid[p] = "."
        else:
            raise ValueError

        break

    groups_left = new_groups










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
