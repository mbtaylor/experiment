import re

def split_keys(line):
    return [key for key in re.split("[\[\]]+", line.replace(' ', ''))
                if key != '']

def keyfunc(key):
    if re.fullmatch('[0-9]', key):
        return lambda x: int(str(x) + key)
    elif re.fullmatch('[*][0-9]', key):
        return lambda x: int(key[1]) * x
    elif re.fullmatch('/[0-9]', key):
        return lambda x: x // int(key[1])
    elif re.fullmatch('[0-9]->[0-9]', key):
        return lambda x: int(str(x).replace(key[0], key[-1]))
    elif key == 'oct':
        return lambda x: int(oct(x)[2:])
    elif key == 'bksp':
        return lambda x: 0 if x <= 9 else int(str(x)[:-1])
    else:
        raise AssertionError

def part1(keys):
    funcs = [keyfunc(key) for key in keys]
    outset = set()
    nf = len(funcs)
    for i in range(0, nf**3):
        value = 0
        k = i
        for j in range(0, 3):
            value = funcs[k % nf](value)
            outset.add(value)
            k = k // nf
    return sum(outset)

line = list(open('data/day05.txt'))[0].rstrip();
# line = '[9] [*9] [/2] [1->9] [oct] [bksp]'

keys = split_keys(line)

print("Part 1:", part1(keys))


