import sys

def read_inputs():
   return [int(line.rstrip()) for line in open(sys.argv[1])]

def sorted_keys():
   count_map = {}
   for v in read_inputs():
      if not v in count_map:
         count_map[v] = 0
      count_map[v] += 1
   sorted_pairs = reversed(sorted(count_map.items(), key=lambda pair: pair[1]))
   sorted_keys = [p[0] for p in sorted_pairs]
   return sorted_keys

def three_product(a):
   return a[0]*a[1]*a[2]

skeys = sorted_keys();
  
print("Part 1:", three_product(skeys))
print("Part 2:", three_product(list(reversed(skeys))))

