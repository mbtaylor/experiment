
class Graph:
    def __init__(self, lines):
        self.nodes = dict()
        for line in lines:
            im = line.index('-')
            inode = int(line[:im])
            ilinks = [int(s) for s in line[im+1:].split(',')]
            for ilink in ilinks:
                self.nodes.setdefault(inode, set()).add(ilink)
                self.nodes.setdefault(ilink, set()).add(inode)

    def neighbours(self, inode):
        return [n for n in self.nodes[inode] if n in self.nodes]

    def ncount(self, inode):
        return len(self.neighbours(inode))

    def strip(self, inodes):
        for n in inodes:
            self.nodes.pop(n)

def part1(graph):
    while True:
        sides = [n for n in graph.nodes if graph.ncount(n) < 4]
        graph.strip(sides)
        if len(graph.nodes) == 1:
            return graph.nodes.popitem()[0]

file = 'data/day06.txt'
lines = [line for line in open(file)]

graph = Graph(lines)


print('Part 1:', part1(graph))
