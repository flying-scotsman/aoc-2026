'''
The waypoints are roygbvroygbv... and so on. This means that any given transition is always
identical - we can pre-compute them and simply roll them out. Or we count them the first time they arise and
then save them - could use a generator.
'''


def next_waypoint():
    pattern = 'roygbv'
    i = 0
    while i < len(pattern):
        yield pattern[i]
        i += 1
        if i == len(pattern):
            i = 0

waypoint_generator = next_waypoint()

def determine_jump(start: str, end: str, transitions: dict) -> int:
    if (start, end) in transitions:
        return transitions[(start, end)]
    if start == end:
        return 6 # Length of waypoint pattern
    cur = ''
    while cur != start:
        cur = next(waypoint_generator)
    count = 0
    while cur != end:
        cur = next(waypoint_generator)
        count += 1
    transitions[(start, cur)] = count
    return count

def part1(program):
    total_distance = 0
    start = 'r'
    all_transitions = dict()

    for code in program:
        total_distance += determine_jump(start, code, all_transitions)
        start = code

    print(f"{total_distance = }")

def part2(program):
    '''
    The most it can ever be is 6. We always start at r, so we just need to rearrange the program
    such that r, v, b, g, y, o is preferred.
    '''
    sorter = {
        'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5
    }
    program = sorted(program, key = lambda x: sorter[x])
    return part1(program)

with open("inputs/day2.txt", "r") as f:
    program = f.read()

part2(program)