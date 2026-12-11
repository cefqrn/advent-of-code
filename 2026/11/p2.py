from enum import Enum, auto
from functools import partial
from math import inf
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

lines = s.splitlines()



instructions = []

class Instruction(Enum):
    ADD = auto()
    SUB = auto()


for line in lines:
    # if "if" in line:
    #     a, b = line.split(" if ")
    #     line = "if "+b + ":" + a

    words = line.split(" ")
    instructions.append(words)


def add_to_all(v, s):
    return tuple(map(partial(add, s), v))


clear = [[2026, 2026]]
while instructions:
    print(len(instructions))
    print(clear)
    words = instructions.pop()
    new_clear = []
    for r in clear:
        lo, hi = r
        assert lo <= hi
        nr = []
        match words:
            case "acc", "=", "acc", "+", b:
                b = int(b)
                nr = [r[0] - b, r[1] - b],
            case "acc", "=", a, "-", "acc":
                # k = z - acc -> acc = z - k
                a = int(a)
                nr = sorted([a - r[0], a - r[1]]),
            case "acc", "=", "acc", "+", b, "if", "acc", "<", n:
                b = int(b)
                n = int(n)
                if n <= lo:
                    nr += r,
                elif hi < n:
                    nr += [r[0] - b, r[1] - b],
                else:
                    nr.append((n + 1, hi))
                    nr.append([r[0] - b, n - b])

                # add what's under and would go into the range
                new = [-inf, n-1]
                new = max(lo - b, new[0]), min(hi - b, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

                # # add what's over and is already in the range
                # new = [n, inf]
                # new = max(lo, new[0]), min(hi, new[1])
                # if new[0] <= new[1]:
                #     nr.append(new)



            case "acc", "=", "acc", "+", b, "if", "acc", ">", n:
                b = int(b)
                n = int(n)
                if hi <= n:
                    nr += r,
                elif n < lo:
                    nr += [r[0] - b, r[1] - b],
                else:
                    nr.append((lo, n))
                    nr.append((n - b, hi - b))

                new = [n, inf]
                new = max(lo - b, new[0]), min(hi - b, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

            case "acc", "=", a, "-", "acc", "if", "acc", "<", n:
                a = int(a)
                n = int(n)
                if n <= lo:
                    nr += r,
                elif hi < n:
                    nr += sorted([a - r[0], a - r[1]]),
                else:
                    nr.append((n + 1, hi))
                    nr.append(sorted([a - r[0], a - r[1]]))

                new = [-inf, n-1]
                new = max(a - lo, new[0]), min(a - hi, new[1])
                if new[0] <= new[1]:
                    nr.append(new)
            case "acc", "=", a, "-", "acc", "if", "acc", ">", n:
                a = int(a)
                n = int(n)
                if hi <= n:
                    nr += r,
                elif n < lo:
                    nr += sorted([a - r[0], a - r[1]]),
                else:
                    nr.append((lo, n))
                    nr.append(sorted([a - (n+1), a - hi]))

                new = [n, inf]
                new = max(a - lo, new[0]), min(a - hi, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

            case z:
                raise ValueError

        new_clear.extend(nr)

    clear = set(map(tuple, new_clear))
    # print(clear, words)

final = []
for r in sorted(map(list, clear)):
    if not final:
        final.append(r)
        continue

    lo, hi = r
    if lo <= final[-1][1]:
        final[-1][1] = max(final[-1][1], hi)
    else:
        final.append(r)

result = sum(b-a+1 for a, b in final)

print(final)



print(result)
