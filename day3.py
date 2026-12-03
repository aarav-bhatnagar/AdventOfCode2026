"""
with open("AdventOfCode/day3input.txt", "r") as file:
    lines = file.read().splitlines()
    width = len(lines[0])
    height = len(lines)
    total = 0
    for x1 in range(width):
        for y in range(height):
            #(x, y) = (0, 0) is top left corner
            if lines[y][x1] == '#':
                #If it is a tree check if it is a square below
                #Only checking below ensure no double counting
                for x2 in range(x1+1, width):
                    if lines[y][x2] == '#':
                        #Formed the top edge of a square
                        squareWidth = x2 - x1
                        if squareWidth <= height - 1 - y:
                            if lines[y+squareWidth][x1] == '#' and lines[y+squareWidth][x2] == '#':
                                total += 1

print(total)
"""

with open("AdventOfCode/day3input.txt", "r") as file:
    lines = file.read().splitlines()

    width = len(lines[0])
    height = len(lines)
    total = 0

    for y1 in range(height):
        for x1 in range(width):
            for y2 in range(y1, height):
                for x2 in range(x1 + 1, width):
                    if lines[y1][x1] == '#' and lines[y2][x2] == '#':
                        dx = x2 - x1
                        dy = y2 - y1

                        x3, y3 = x1 - dy, y1 + dx
                        x4, y4 = x2 - dy, y2 + dx

                        if 0 <= x3 < width and 0 <= y3 < height and 0 <= x4 < width and 0 <= y4 < height:
                            if lines[y3][x3] == '#' and lines[y4][x4] == '#':
                                total += 1

print(total)