import sys

count_map = {}

for v in [int(line.rstrip()) for line in open(sys.argv[1])]:
   if not v in count_map:
      count_map[v] = 0
   count_map[v] += 1

# print([i[0] for i in count_map.items()])
sorted_pairs = reversed(sorted(count_map.items(), key=lambda pair: pair[1]))
sorted_keys = [p[0] for p in sorted_pairs]

product = sorted_keys[0] * sorted_keys[1] * sorted_keys[2]

print(product)

   
