
def read_lines(file):
    return [line.rstrip() for line in open(file)]

def cost(line):
    for period in range(1, len(line) + 1):
        if can_instruct(line, period):
            return period
    raise AssertionError

def chunk_count(length, chunk_size):
    return ((length - 1) // chunk_size) + 1

def can_instruct(line, period):
    nchunk = chunk_count(len(line), period)
    for il in range(0, period):
        code = '?'
        for ich in range(0, nchunk):
            ix = ich * period + il
            if ix < len(line):
                chr = line[ix]
                if code == '?':
                    code = chr
                elif chr not in (code, '?'):
                    return False
    return True

def part1(lines):
    return sum(cost(line) for line in lines)

def part2(lines):
    return cost("".join(lines))

file = "data/day04.txt"
input = read_lines(file)

print("Part 1:", part1(input))
print("Part 2:", part2(input))
