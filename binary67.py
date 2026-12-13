import random

six = [
    " ##### ",
    "##     ",
    "##     ",
    "###### ",
    "##   ##",
    "##   ##",
    " ##### "
]

seven = [
    "#######",
    "     ##",
    "    ## ",
    "   ##  ",
    "  ##   ",
    "  ##   ",
    "  ##   "
]

for i in range(7):
    for _ in range(3):
        line = six[i] + "   " + seven[i]

        result = ""

        for char in line:
            if char == "#":
                result += "".join(random.choices("01", k=4))
            else:
                result += " " * 4

        print(result)