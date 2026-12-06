import math

class Graph:
    nodes = dict()

    def read_lines(self, lines):
        for line in lines:
            im = line.index('-')
            inode = int(line[:im])
            ilinks = [int(s) for s in line[im+1:].split(',')]
            for ilink in ilinks:
                self.nodes.setdefault(inode, set()).add(ilink)
                self.nodes.setdefault(ilink, set()).add(inode)

    def copy(self):
        g = Graph()
        g.nodes = self.nodes.copy()
        return g

    def neighbours(self, inode):
        return [n for n in self.nodes[inode] if n in self.nodes]

    def ncount(self, inode):
        return len(self.neighbours(inode))

    def strip(self, inodes):
        for n in inodes:
            self.nodes.pop(n)

    def corners(self):
        return [n for n in self.nodes if self.ncount(n) == 2]

    def read_row(self, corner0, dir=False, lastrow=False):
        row = [corner0]
        next_corner = None
        n0 = corner0
        while True:
            nexts = [n for n in self.nodes[n0]
                     if self.ncount(n) < 4 and n not in row]
            n1 = nexts[min(len(nexts) - 1, 1 if dir else 0)]
            if next_corner is None:
               next_corner = nexts[min(len(nexts) - 1, 0 if dir else 1)]
            row.append(n1)
            if self.ncount(n1) == (1 if lastrow else 2):
                break
            n0 = n1
        return (row, next_corner)

    def strip_nodes(self, removables):
        for neighbours in self.nodes.values():
            for rn in removables:
                neighbours.discard(rn)
        for rn in removables:
            self.nodes.pop(rn)

    def rows(self):
        rows = []
        c0 = self.corners()[0]
        nx = None
        while self.nodes:
            (row, c1) = self.read_row(c0, dir=False)
            if nx is None:
                nx = len(row)
            elif len(self.nodes) == nx:
                (row, c1) = self.read_row(c0, lastrow=True)
            elif len(row) != nx:
                (row, c1) = self.read_row(c0, dir=True)
            c0 = c1
            rows.append(row)
            self.strip_nodes(row)
        return rows

def part1(graph):
    graph = graph.copy()
    while True:
        sides = [n for n in graph.nodes if graph.ncount(n) < 4]
        graph.strip(sides)
        if len(graph.nodes) == 1:
            return graph.nodes.popitem()[0]

def part2(graph):
    rows = graph.copy().rows()
    for r in rows: print(r)

file = 'test.txt'
# file = 'data/day06.txt'
lines = [line for line in open(file)]

graph = Graph()
graph.read_lines(lines)

print('Part 1:', part1(graph))
print('Part 2:', part2(graph))


