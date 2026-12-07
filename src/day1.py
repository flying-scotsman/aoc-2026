# Enter all IDs into a dictionary
# Sort dict by count and multiply

from collections import defaultdict
from math import prod

with open("inputs/day1.txt", "r") as f:
    lines = f.readlines()

counter = defaultdict(int)

for l in lines:
    counter[int(l)] += 1

def solution(counter: dict, part2 = False):
    items = sorted(list(counter.items()), key = lambda x: x[1], reverse=not part2)
    total = prod(i[0] for i in items[:3])
    print(f"{total = }")

solution(counter, True)

