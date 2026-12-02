import sys

R = 6
program = list(open('data/day02.txt'))[0].rstrip()

def index(c):
    if c == 'r':
        return 0
    elif c == 'o':
        return 1
    elif c == 'y':
        return 2
    elif c == 'g':
        return 3
    elif c == 'b':
        return 4
    elif c == 'v':
        return 5
    else:
        raise Error

def part1(prog):
    ipos = 0
    for c in prog:
        ic = index(c)
        ij = (ipos // R) * R + ic
        id = ij - ipos
        while id <= 0:
            id += R
        ipos += id
    return ipos

print("Part 1:", part1(program))

