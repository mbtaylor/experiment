import re

def create_tree(lines):
    tree = {}
    for line in lines:
        name, func = parse_line(line)
        tree[name] = func
    return tree

def parse_line(line):
    m = re.match('([A-Z]+) is at ([0-9]+),([0-9]+)', line)
    if m:
        name, x, y = m.groups()
        return (name, lambda t: (int(x),int(y)))
    m = re.match('([A-Z]+) is ([+-][0-9]+),([+-][0-9]+) from ([A-Z]+)', line)
    if m:
        name, dx, dy, rname = m.groups()
        def f(t):
            x0, y0 = t[rname](t)
            return (x0+int(dx), y0+int(dy))
        return (name, f)
    m = re.match('([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line)
    if m:
        name, n1, n2 = m.groups()
        def f(t):
            x1, y1 = t[n1](t)
            x2, y2 = t[n2](t)
            return ((int(x1)+int(x2))//2, (int(y1)+int(y2))//2)
        return (name, f)
    assert False

def part1(tree):
    return tree['SHOVEL'](tree)


file = 'data/day07.txt'

lines = [line for line in open(file)]

tree = create_tree(lines)

print("Part 1:", part1(tree))
