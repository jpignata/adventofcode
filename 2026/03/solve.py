import sys

trees = set()
maxx = 0

for y, line in enumerate(sys.stdin):
    for x, char in enumerate(line):
        maxx = max(maxx, x)

        if char == "#":
            trees.add((x, y))


def part1():
    total = 0

    for x, y in trees:
        for size in range(1, maxx + 1):
            points = [
                (x + size, y),
                (x, y + size),
                (x + size, y + size),
            ]

            total += all(point in trees for point in points)

    return total


def part2():
    total = 0

    for x1, y1 in trees:
        for x2, y2 in trees:
            dx = x2 - x1
            dy = y2 - y1

            points = [
                (x1 - dy, y1 + dx),
                (x2 - dy, y2 + dx),
            ]

            total += (x1, y1) != (x2, y2) and all(
                point in trees for point in points
            )

    return total // 4


print("Part 1:", part1())
print("Part 2:", part2())
