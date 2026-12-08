'''
How do we encode the placeholder? Do we need to?
Ah, the algorithm is something like this:
- Check how many individual letters there are to set minimum sequence length
- Iterate through the barcode, saving candidate sequences
- You have to check the whole barcode, in case there are subsequences which then aren't repeated, like bgbgrvrv - this would actually be 8
- You check the smallest possible sequence for validity at each step. With ?rv, you know it has to be 2 at a minimum. I thought you could maybe stop at ?r, but what if it's ?r?v? That's actually 4, but of course it is.
'''

def compatible(a, b):
    return len(a) == len(b) and all(
        x == y or x == "?" or y == "?"
        for x, y in zip(a, b)
    )

with open("inputs/day4.txt") as f:
    barcodes = [line.rstrip() for line in f]

total_instructions = 0

for barcode in barcodes:
    barcode_set = set(barcode)
    if '?' in barcode_set:
        barcode_set.remove('?')
    min_length = len(barcode_set)
    # If min_length is zero or one, one instruction is the minimum
    if min_length < 2:
        print(f"Instruction length for {barcode}: 1")
        total_instructions += 1
        continue
    while True:
        # Interesting - my algorithm doesn't work for ???b?go? for example, because ??? matches everything.
        # Is it a necessary condition that there is at least one of the barcode set in the sequence?
        sequence = barcode[:min_length]
        valid = True
        for i, colour in enumerate(barcode[min_length:]):
            i %= len(sequence)
            if colour != sequence[i] and not (colour == '?' or sequence[i] == '?'):
                valid = False
                break

        # Check validity of sequence
        sequence_set = set(sequence)
        if '?' in sequence_set:
            sequence_set.remove('?')

        if valid and len(sequence_set) > 0:
            print(f"Instruction length for {barcode}: {len(sequence)}")
            total_instructions += len(sequence)
            break
        
        min_length += 1

print(f"{total_instructions = }")