import sys

SEQ = 'roygbv'

R = len(SEQ)

program = list(open('data/day02.txt'))[0].rstrip()

def index(c):
    i = 0;
    for k in SEQ:
        if c == k:
            return i;
        i += 1
    raise Error

def part1(prog):
    ipos = 0
    pl = len(prog)
    for c in prog:
        ic = index(c)
        ij = (ipos // R) * R + ic
        id = ( pl * R + ( ij - ipos ) ) % R
        ipos += R if id == 0 else id
    return ipos

print("Part 1:", part1(program))

