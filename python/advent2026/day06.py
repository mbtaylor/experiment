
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

    def read_row0(self, corner, dir=False):
        row = [corner]
        n0 = corner
        while True:
            nexts = [n for n in self.nodes[n0]
                     if self.ncount(n) < 4 and n not in row]
            n1 = nexts[1 if (dir and len(nexts)>1) else 0]
            row.append(n1)
            if self.ncount(n1) == 2:
                break
            n0 = n1
        return row

    def read_rows(self, corner0=None, dir=False):
        if corner0 is None:
            corner0 = self.corners()[0]
        row0 = self.read_row0(corner0, dir=dir)
        used = set()
        rows = []
        while True:
            for n in row0:
                used.add(n)
            rows.append(row0)
            if len(used) == len(self.nodes):
                break
            row1 = []
            for n in row0:
                row1.append([n for n in self.nodes[n] if n not in used][0])
            row0 = row1
        return rows

def find_offset(row_list, inode, px, py):
    for iy in range(0, len(row_list)):
        for ix in range(0, len(row_list[0])):
            if row_list[iy][ix] == inode:
                return (px - ix, py - iy)
    assert False

def part1(graph):
    graph = graph.copy()
    while True:
        sides = [n for n in graph.nodes if graph.ncount(n) < 4]
        graph.strip(sides)
        if len(graph.nodes) == 1:
            return graph.nodes.popitem()[0]

def part2(graph):
    for c0 in graph.corners():
        for dir in (False, True):
            rows = graph.read_rows(c0, dir=dir)
            o1 = find_offset(rows, 1, 47, 30)
            o2 = find_offset(rows, 2, 29, 59)
            o3 = find_offset(rows, 3, 56, 35)
            if o1 == o2 and o2 == o3:
                o2026 = find_offset(rows, 2026, 0, 0)
                return (o1[0] - o2026[0], o1[1] - o2026[1])

file = 'data/day06.txt'

graph = Graph()
graph.read_lines([line for line in open(file)])

print('Part 1:', part1(graph))
print('Part 2:', part2(graph))

