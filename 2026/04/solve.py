import sys


def solve(barcode):
    for length in range(1, len(barcode) + 1):
        groups = [
            {char for char in barcode[start::length] if char != "?"}
            for start in range(length)
        ]

        if all(len(group) <= 1 for group in groups):
            return length

    return -1


barcodes = [barcode.strip() for barcode in sys.stdin]

print("Part 1:", sum(solve(barcode) for barcode in barcodes))
print("Part 2:", solve("".join(barcodes)))
