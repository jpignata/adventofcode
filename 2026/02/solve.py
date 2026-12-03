import sys
from collections import defaultdict

waypoints = "roygbv"
directions = sys.stdin.readline().strip()
dists = defaultdict(dict)

for pos1, waypoint1 in enumerate(waypoints):
    for pos2, waypoint2 in enumerate(waypoints):
        if pos2 > pos1:
            dists[waypoint1][waypoint2] = pos2 - pos1
        else:
            dists[waypoint1][waypoint2] = (len(waypoints) - pos1) + pos2


def part1():
    total = 0
    current = "r"

    for next_direction in directions:
        total += dists[current][next_direction]
        current = next_direction

    return total


def part2():
    total = 0
    current = previous = 0
    steps = {letter: directions.count(letter) for letter in waypoints}

    while steps:
        curr = waypoints[current]
        prev = waypoints[previous]

        if steps[curr]:
            steps[curr] -= 1
            total += dists[prev][curr]
            previous = current
        else:
            del steps[curr]
            current -= 1

    return total


print("Part 1:", part1())
print("Part 2:", part2())
