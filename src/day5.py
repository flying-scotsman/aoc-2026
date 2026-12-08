from functools import partial

def validate(orig: str, new: str, part2: bool):
    if len(new) <= 4 or not part2:
        return new
        
    return orig

def append(s: str, val: str, part2 = False) -> str:
    if '0' == s:
        return val

    return validate(s, s + val, part2)

def multiply(s: str, val: str, part2 = False) -> str:
    if '0' == s:
        return s

    return validate(s, str(int(s) * int(val)), part2)

def divide(s: str, val: str) -> str:
    if '0' == s:
        return s
    if '0' == val:
        raise RuntimeError
    return str(int(s) // int(val))

def replace(s: str, val: str, old: str) -> str:
    if '0' == s:
        return val
    return s.replace(old, val)

def octal(s: str, part2 = False) -> str:
    return validate(s, oct(int(s))[2:], part2)

def bksp(s: str) -> str:
    if '0' == s or len(s) == 1:
        return '0'
    return s[:-1]

def parse_button(button: str, part2 = False):
    button = button[1:-1]
    if button == 'oct':
        return partial(octal, part2 = part2)
    elif button == 'bksp':
        return bksp
    elif '->' in button:
        parts = button.split('->')
        return partial(replace, val=parts[1], old=parts[0])
    elif '/' in button:
        return partial(divide, val=button[1:])
    elif '*' in button:
        return partial(multiply, val=button[1:], part2=part2)
    return partial(append, val=button, part2=part2)



def part1(buttons, seen_numbers):
    buttons = [parse_button(b) for b in buttons]
    for _ in range(3):
        new_numbers = set()
        for b in buttons:
            for n in seen_numbers:
                new_numbers.add(b(n))
        seen_numbers = seen_numbers.union(new_numbers)

    print(f"Total sum: {sum([int(n) for n in seen_numbers])}")

def part2(buttons, seen_numbers):
    buttons = [parse_button(b, True) for b in buttons]
    while True:
        new_numbers = set()
        for b in buttons:
            for n in seen_numbers:
                new_numbers.add(b(n))
        if not new_numbers - seen_numbers:
            break
        seen_numbers = seen_numbers.union(new_numbers)
    print(f"Total sum: {sum([int(n) for n in seen_numbers])}")


with open("inputs/day5.tzt") as f:
    input = f.read()

buttons = input.split(' ')

seen_numbers = {'0'}

part2(buttons, seen_numbers)