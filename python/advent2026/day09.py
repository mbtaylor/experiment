import re

class Board:
    costs = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13,}

    def __init__(self, file):
        self.lines = [list(line.rstrip()) for line in open(file)]
        self.nx = len(self.lines[0])
        self.ny = len(self.lines)

    def get(self, ix, iy):
        return self.lines[iy][ix] if (0<=ix<self.nx and 0<=iy<self.ny) else '#'

    def put(self, ix, iy, c):
        self.lines[iy][ix] = c

    def cost(self):
        c = 0
        for iy in range(0, self.ny):
            for ix in range(0, self.nx):
                fact = 1 + iy + 1000 * ix
                c += fact * self.costs[self.lines[iy][ix]]
        return c

    def __repr__(self):
        return '\n'.join(''.join(line) for line in self.lines)

# n4 shape:
#    1
#   0.2
#    3
# (y increasing down)

straces = {
    '..##': 'J',
    '#..#': 'L',
    '##..': 'F',
    '.##.': '7',
    '.#.#': '-',
    '#.#.': '|',
}

sres = {
    '[-FL].[-J7].': '-',
    '.[|F7].[|JL]': '|',
    '[-FL][|F7]..': 'J',
    '.[|F7][-J7].': 'L',
    '..[-J7][|LJ]': 'F',
    '[-LF]..[|LJ]': '7',
}

def get_trace(n4):
    t1 = straces.get(''.join(simplify_n4(n4)))
    if t1:
        return t1;
    undot4 = undot_n4(n4)
    for regex, c in sres.items():
        if re.fullmatch(regex, undot4):
            return c
    return None

def simplify_n4(n4):
    n4 = n4.copy()
    if n4[0] in '-FL': n4[0] = '.'
    if n4[0] in '|7J': n4[0] = '#'
    if n4[1] in '|F7': n4[1] = '.'
    if n4[1] in '-LJ': n4[1] = '#'
    if n4[2] in '-7J': n4[2] = '.'
    if n4[2] in '|FL': n4[2] = '#'
    if n4[3] in '|LJ': n4[3] = '.'
    if n4[3] in '-F7': n4[3] = '#'
    for c in n4: assert c in '#.'
    return n4

def undot_n4(n4):
    return ''.join(' ' if c=='.' else c for c in n4)

def add_traces(b):
    while True:
        nfix = 0
        for iy in range(0, b.ny):
            for ix in range(0, b.nx):
                if b.get(ix, iy) == '.':
                    n4 = [b.get(ix-1,iy),
                          b.get(ix,  iy-1),
                          b.get(ix+1,iy),
                          b.get(ix,  iy+1)]
                    simplify_n4(n4)
                    trace = get_trace(n4)
                    if trace:
                        b.put(ix, iy, trace)
                        nfix += 1
        if nfix == 0:
            break

def part1(file):
    b = Board(file)
    add_traces(b)
    return b.cost()

# file = 'test.txt'
file = 'data/day09.txt'

print("Part 1:", part1(file))

