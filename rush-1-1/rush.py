import sys


def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    for row in range(y):
        line = ""

        for col in range(x):
            if (row == 0 or row == y - 1):
                if col == 0 or col == x - 1:
                    line += "o"
                else:
                    line += "-"
            else:
                if col == 0 or col == x - 1:
                    line += "|"
                else:
                    line += " "

        print(line)