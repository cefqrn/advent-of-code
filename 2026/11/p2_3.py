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
    print(len(instructions), len(clear), sum(b-a+1 for a, b in clear))
    # print(clear)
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

                # add what's under and would go into the range
                new = [-inf, n-1]
                new = max(lo - b, new[0]), min(hi - b, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

                # add what's over and is already in the range
                new = [n, inf]
                new = max(lo, new[0]), min(hi, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

            case "acc", "=", "acc", "+", b, "if", "acc", ">", n:
                b = int(b)
                n = int(n)

                new = [n+1, inf]
                new = max(lo - b, new[0]), min(hi - b, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

                new = [-inf, n]
                new = max(lo, new[0]), min(hi, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

            case "acc", "=", a, "-", "acc", "if", "acc", "<", n:
                a = int(a)
                n = int(n)

                k, l = sorted([a-lo, a-hi])

                new = [-inf, n-1]
                new = max(k, new[0]), min(l, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

                new = [n, inf]
                new = max(lo, new[0]), min(hi, new[1])
                if new[0] <= new[1]:
                    nr.append(new)
            case "acc", "=", a, "-", "acc", "if", "acc", ">", n:
                a = int(a)
                n = int(n)

                k, l = sorted([a-lo, a-hi])

                new = [n+1, inf]
                new = max(k, new[0]), min(l, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

                new = [-inf, n]
                new = max(lo, new[0]), min(hi, new[1])
                if new[0] <= new[1]:
                    nr.append(new)

            case z:
                raise ValueError

        new_clear.extend(nr)

    final = []
    for r in sorted(map(list, new_clear)):
        if not final:
            final.append(r)
            continue

        lo, hi = r
        if lo <= final[-1][1] + 1:
            final[-1][1] = max(final[-1][1], hi)
        else:
            final.append(r)

    # print(final, words)

    clear = final


result = sum(b-a+1 for a, b in clear)

print(final)



print(result)
