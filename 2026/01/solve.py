import sys
from collections import Counter
from math import prod

numbers = [num for num, _ in Counter(int(line) for line in sys.stdin).most_common()]

print("Part 1:", prod(numbers[:3]))
print("Part 2:", prod(numbers[-3:]))
