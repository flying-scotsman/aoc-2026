def instruction_length(barcode):
    distinct_colours = set(barcode) - {"?"}
    for length in range(max(1, len(distinct_colours)), len(barcode) + 1):
        colours_by_position = [set() for _ in range(length)]
        for i, colour in enumerate(barcode):
            if colour != "?":
                colours_by_position[i % length].add(colour)
        if all(len(colours) <= 1 for colours in colours_by_position):
            return length
    raise ValueError(f"No instruction matches barcode {barcode!r}")

def part1():
    with open("inputs/day4.txt") as f:
        barcodes = [line.rstrip() for line in f]

    total_instructions = 0

    for barcode in barcodes:
        length = instruction_length(barcode)
        # print(f"Instruction length for {barcode}: {length}")
        total_instructions += length

    print(f"{total_instructions = }")

def part2():
    with open("inputs/day4.txt") as f:
        barcodes = [line.rstrip() for line in f]
    barcode = "".join(barcodes)
    print(f"Instruction length: {instruction_length(barcode)}")

part2()