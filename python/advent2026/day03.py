
class Grid:
    def __init__(self, fname):
        self.lines = list(line.rstrip() for line in open(fname))
        self.dx = len(self.lines[0])
        self.dy = len(self.lines)

    def chr(self, x, y):
        return self.lines[y][x]

    def is_tree(self, x, y):
        return self.chr(x, y) == '#'

    def is_tree_safe(self, x, y):
        return (x >= 0 and x < self.dx and
                y >= 0 and y < self.dy and
                self.is_tree(x, y))


def part1(grid):
    nsquare = 0
    for iy in range(0, grid.dy):
        for ix in range(0, grid.dx):
            if grid.is_tree(ix, iy):
                for jx in range(ix + 1, grid.dx):
                    side = jx - ix
                    if (grid.is_tree_safe(ix+side, iy) and
                        grid.is_tree_safe(ix, iy+side) and
                        grid.is_tree_safe(ix+side, iy+side)):
                        nsquare += 1
    return nsquare

def part2(grid):
    nsquare = 0;
    for iy in range(0, grid.dy):
        for ix in range( 0, grid.dx):
            if grid.is_tree(ix, iy):
                for jx in range(ix + 1, grid.dx):
                    kx = jx - ix
                    for jy in range(iy, grid.dy):
                        ky = jy - iy
                        if (grid.is_tree_safe(ix+kx, iy+ky) and
                            grid.is_tree_safe(ix-ky, iy+kx) and
                            grid.is_tree_safe(ix+kx-ky, iy+kx+ky)):
                            nsquare += 1
    return nsquare

g = Grid("data/day03.txt")

print("Part 1: ", part1(g))
print("Part 2: ", part2(g))
