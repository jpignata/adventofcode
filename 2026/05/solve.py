import re
import sys
from itertools import product

labels = re.findall(r"\[([^\]]*)\]", sys.stdin.readline())
buttons = []

for label in labels:
    if label == "oct":
        buttons.append(("oct",))
    elif "->" in label:
        buttons.append(("->", label[0], label[-1]))
    elif label == "bksp":
        buttons.append(("bksp",))
    elif label.startswith("*"):
        buttons.append(("*", label[1:]))
    elif label.startswith("/"):
        buttons.append(("/", label[1:]))
    else:
        buttons.append(("append", label))


def press(button, display):
    match button:
        case ("oct",):
            next_display = str(oct(int(display))[2:])
        case ("bksp",):
            next_display = display[:-1] if len(display) > 1 else "0"
        case ("append", x):
            next_display = x if display == "0" else display + x
        case ("->", x, y):
            next_display = display.replace(x, y)
        case ("*", x):
            next_display = str(int(display) * int(x))
        case ("/", x):
            next_display = str(int(display) // int(x))

    if len(next_display) > 4:
        return display

    return next_display


def part1():
    results = set()

    for combination in [p for r in range(1, 4) for p in product(buttons, repeat=r)]:
        display = "0"

        for button in combination:
            display = press(button, display)

        results.add(int(display))

    return sum(results)


def part2():
    results = set()
    s = [(button, "0") for button in buttons]

    while s:
        button, display = s.pop()
        display = press(button, display)

        if int(display) not in results:
            results.add(int(display))

            for next_button in buttons:
                s.append((next_button, display))

    return sum(results)


print("Part 1:", part1())
print("Part 2:", part2())
