from fractions import Fraction
from itertools import chain, repeat
from operator import mul, sub
from re import findall

with open("input") as f:
    s = f.read()

variables = {x: i for i, x in enumerate(chain.from_iterable((f"{v}.x", f"{v}.y") for v in set(findall("[A-Z]+", s))))}
row_length = len(variables) + 1

rows = []
def create_row(constant, coefficients):
    rows.append(row := [0] * row_length)
    row[-1] = constant
    for k, v in coefficients.items():
        row[variables[k]] = v

for line in s.splitlines():
    match line.split():
        case p, "is", "at", coords:
            x, y = map(int, coords.split(","))
            create_row(x, {f"{p}.x": 1})
            create_row(y, {f"{p}.y": 1})

        case p, "is", coords, "from", q:
            x, y = map(int, coords.split(","))
            create_row(x, {f"{p}.x": 1, f"{q}.x": -1})
            create_row(y, {f"{p}.y": 1, f"{q}.y": -1})

        case p, "is", "between", a, "and", b:
            create_row(0, {f"{p}.x": 2, f"{a}.x": -1, f"{b}.x": -1})
            create_row(0, {f"{p}.y": 2, f"{a}.y": -1, f"{b}.y": -1})

        case z:
            raise ValueError

def vector_sub(a, b):
    return list(map(sub, a, b))

def vector_mul(a, f):
    return list(map(mul, a, repeat(f)))

def vector_div(a, f):
    return list(map(Fraction, a, repeat(f)))

variable_index = 0
for i in range(len(rows)):
    while not rows[i][variable_index]:
        for j, row in enumerate(rows[i+1:], i+1):  # noqa: B007
            if row[variable_index]:
                break
        else:
            variable_index += 1
            continue

        rows[i], rows[j] = rows[j], rows[i]
        break

    rows[i] = vector_div(rows[i], rows[i][variable_index])
    for j, row in enumerate(rows):
        if j == i:
            continue
        if not row[variable_index]:
            continue

        rows[j] = vector_sub(rows[j], vector_mul(rows[i], rows[j][variable_index]))

transposed = tuple(zip(*rows))

i = transposed[variables["SHOVEL.x"]].index(1)
x1 = rows[i][-1]
i = transposed[variables["SHOVEL.y"]].index(1)
y1 = rows[i][-1]

i = transposed[variables["X.x"]].index(1)
x2 = rows[i][-1]
i = transposed[variables["X.y"]].index(1)
y2 = rows[i][-1]

print(x1, y1, sep=",")
print(x2, y2, sep=",")
