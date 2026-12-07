from contextlib import suppress
from functools import cache
from re import findall
from collections import Counter, defaultdict, deque
from itertools import pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

result = 0
grid = {}
data = []


from typing import NamedTuple

class Vec2(NamedTuple):
    x: int
    y: int

    def __add__(self, other):
        x, y = other
        return Vec2(self.x + x, self.y + y)

    __radd__ = __add__

    def __fdiv__(self, other):
        return Vec2(self.x // other, self.y // other)

    def __sub__(self, other):
        x, y = other
        return Vec2(self.x - x, self.y - y)

    def __rmul__(self, f):
        return Vec2(f*self.x, f*self.y)


grid = {}

distances = {}
betweens = {}

lines = s.splitlines()
height = len(lines)

constraints = []
variables = {}


from z3 import Int, Solver, sat
from z3 import Real


def get_or_create_var_for(p):
    if p in variables:
        return variables[p]
    variables[p] = result = Real(f"{p}_x"), Real(f"{p}_y")
    return result

edges = defaultdict(set)

for y, line in enumerate(lines):
    words = line.split(" ")
    digits = tuple(map(int, findall(r"[+-]?\d+", line)))

    match words:
        case p, "is", "at", coords:
            x, y =  Vec2(*map(int, coords.split(",")))
            px, py = get_or_create_var_for(p)
            constraints.append(px == x)
            constraints.append(py == y)

        case p, "is", coords, "from", q:
            dx, dy = Vec2(*map(int, coords.split(",")))

            px, py = get_or_create_var_for(p)
            qx, qy = get_or_create_var_for(q)

            constraints.append(px == qx + dx)
            constraints.append(py == qy + dy)

            edges[p].add(q)
            edges[q].add(p)


        case p, "is", "between", a, "and", b:
            px, py = get_or_create_var_for(p)
            ax, ay = get_or_create_var_for(a)
            bx, by = get_or_create_var_for(b)

            # constraints.append(2 * px == ax + bx)
            # constraints.append(2 * py == ay + by)

            constraints.append(2 * px == ax + bx)
            constraints.append(2 * py == ay + by)

            edges[p].add(a)
            edges[p].add(b)
            edges[a].add(p)
            edges[a].add(b)
            edges[b].add(p)
            edges[b].add(a)
        case z:
            raise ValueError



# left = ["X"]
# seen = set()
# while left:
#     curr = left.pop()
#     if curr in seen: continue
#     seen.add(curr)
#     left.extend(edges[curr])

# print(len(seen))


# print(variables)

# exit()
s = Solver()
for constraint in constraints:
    s.add(constraint)

assert s.check() == sat
solution = s.model()

x, y = get_or_create_var_for("X")
print(solution[x], solution[y], sep=",")
