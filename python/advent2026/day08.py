
class Params:
    def __init__(self, file):
        d = dict()
        for line in open(file):
            line = line.rstrip()
            ic = line.index(':')
            key = line[:ic]
            value = line[ic+1:].lstrip()
            d[key] = value
        self.seed = d['Seed']
        self.start = int(d['Password start'])
        self.len = int(d['Password length'])

def part1(params):
    txt = params.seed
    i = 1
    while len(txt) < (params.start + params.len):
        txt += ''.join(reversed(txt[i-1:2*i-1]))
        i += 1
    return txt[params.start-1:params.start-1+params.len]

file = "data/day08.txt"

p = Params(file)

print("Part 1:", part1(p))

   
 
