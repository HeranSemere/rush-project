import sys


def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    for row in range(y):
        line = ""

        for col in range(x):

            if y == 1:
                line += "*"

            elif x == 1:
                line += "*"

            elif row == 0:
                if col == 0:
                    line += "/"
                elif col == x - 1:
                    line += "\\"
                else:
                    line += "*"

            elif row == y - 1:
                if col == 0:
                    line += "\\"
                elif col == x - 1:
                    line += "/"
                else:
                    line += "*"

            else:
                if col == 0 or col == x - 1:
                    line += "*"
                else:
                    line += " "

        print(line)