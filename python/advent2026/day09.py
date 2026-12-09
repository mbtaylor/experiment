

class Board:
    def __init__(self, file):
        self.lines = [list(line.rstrip()) for line in open(file)]
        self.nx = len(self.lines[0])
        self.ny = len(self.lines)

    def get(self, ix, iy):
        return self.lines[iy][ix] if (0<=ix<self.nx and 0<=iy<self.ny) else '#'

    def put(self, ix, iy, c):
        self.lines[iy][ix] = c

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

def get_trace(n4):
    t1 = straces.get(''.join(simplify_n4(n4)))
    if t1:
        return t1;
    if n4[0] in '-FL' and n4[2] in '-J7':
        return '-'
    if n4[1] in '|F7' and n4[2] in '|LJ':
        return '|'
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
        print(nfix)
        if nfix == 0:
            break
    

file = 'test1.txt'

board = Board(file)
add_traces(board)
print()
print(board)
print()


# print("Part 1:", part1(board))
