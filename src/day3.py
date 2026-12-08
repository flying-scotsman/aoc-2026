'''
For any given corner, the other corners are well-defined, so I can check them.
This has quadratic complexity though. I should be able to gather all the filled cells and determine
which squares I have using some heuristics. This is then linear in its lookup complexity, because I
can gather multiple square candidates along a line, but in the other dimension it's O(1) once I have a
candidate. This should still be close to optimal.
I can save a hash set of tuples of corners to avoid counting squares more than once.
'''

from aoc_helpers import Grid

map = Grid.from_filename("inputs/day3.txt")
seen_squares = set()

trees = []
for r in range(map.num_cols):
    for c in range(map.num_rows):
        if map[(r, c)] == '#':
            trees.append((r, c))

# For each tree, we determine if it's part of a square by first looking in the row for other trees
for tree in trees:
    r = tree[0]
    c = tree[1]
    for i, pos in enumerate(map[r]):
        if i == c:
            continue
        if pos == '.':
            continue
        # Potential square, now check the rest of the map
        if map[(abs(i-c) + r, c)] == '#' and map[(abs(i-c) + r, i)] == '#':
            seen_squares.add(tuple(sorted((
                (r, c),
                (r, i),
                (abs(i-c) + r, c),
                (abs(i-c) + r, i)
            ))))

print(f"Number of squares: {len(seen_squares)}")