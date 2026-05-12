import sys


def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    for row in range(y):
        line = ""

        for col in range(x):

            if x == 1 or y == 1:
                line += "B"

            elif row == 0:
                if col == 0:
                    line += "A"
                elif col == x - 1:
                    line += "C"
                else:
                    line += "B"

            elif row == y - 1:
                if col == 0:
                    line += "C"
                elif col == x - 1:
                    line += "A"
                else:
                    line += "B"

            else:
                if col == 0 or col == x - 1:
                    line += "B"
                else:
                    line += " "

        print(line)