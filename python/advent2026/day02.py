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

def distance(prog):
    ipos = 0
    pl = len(prog)
    for c in prog:
        ic = index(c)
        ij = (ipos // R) * R + ic
        id = ( pl * R + ( ij - ipos ) ) % R
        ipos += R if id == 0 else id
    return ipos

def part2(prog):
    ic = 0;
    counts = {}
    for c in SEQ:
        counts[c] = 0;
    for c in prog:
        counts[c] += 1
    ic = 0
    dist = 0
    while True:
        for step in reversed(range(1,7)):
            c1 = SEQ[(ic+step) % R]
            if counts[c1] > 0:
                counts[c1] -= 1
                ic += step
                break
            if step == 1:
                return ic

print("Part 1:", distance(program))
print("Part 2:", part2(program))

