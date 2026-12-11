import re

def parse_line(line):
    nre = '([+-]?[0-9]+)'
    m1 = re.match('acc = acc [+] ' + nre + '(.*)', line)
    m2 = re.match('acc = ' + nre + ' - acc(.*)', line)
    if m1:
        num1 = int(m1.group(1))
        fa = lambda x: num1 + x
        ctxt = m1.group(2)
    elif m2:
        num2 = int(m2.group(1))
        fa = lambda x: num2 - x
        ctxt = m2.group(2)
    else:
        raise AssertionError
    if ctxt:
        m3 = re.match(' if acc ([<>]) ' + nre, ctxt);
        cchr = m3.group(1)
        num3 = int(m3.group(2))
        if m3:
            if cchr == '<':
                fc = lambda x: x < num3
            elif cchr == '>':
                fc = lambda x: x > num3
            else:
                raise AssertionError
        fac = lambda x: fa(x) if fc(x) else x
        fac.txt = line
        return fac
    else:
        fa.txt = line
        return fa

def part1(lines):
    acc = 2026
    for f in (parse_line(line) for line in lines):
        acc = f(acc)
    return acc

file = 'test11.txt'
file = 'data/day11.txt'

lines = [line.rstrip() for line in open(file)]

print("Part 1: ", part1(lines))

