# Advent of Code - Day 2

from collections import defaultdict

from aoc import get_input

colours = "roygbv"
posDict = {colour: i for i, colour in enumerate(colours)}


def getTotalDistance():
    program = get_input()

    dist = 0

    for i, colour in enumerate(program):
        prev = 0 if i == 0 else posDict[program[i - 1]]
        cur = posDict[colour]
        difference = cur - prev
        dist += difference if difference > 0 else difference + len(colours)

    return dist


def getFarthestDist(cur, counts):
    dist = 6
    while counts[cur] == 0:
        cur = colours[5] if posDict[cur] == 0 else colours[posDict[cur] - 1]
        dist -= 1
    return cur, dist


# def getRarrangedDist(program):
#     # try everything
#     def rec(pos):
#         if pos >= len(program):
#             return


def getRearrangedDist(program):
    # go through program
    # get counts for each roygbv
    # increment counter for 0, len(program)
    # find next highest distance for each position
    counts = defaultdict(int)

    for color in program:
        counts[color] += 1

    dist = 0

    cur = "r"
    for i in range(len(program)):
        # roygbv
        cur, farthest = getFarthestDist(cur, counts)
        # print(f"{cur=} {farthest=}")
        dist += farthest
        counts[cur] -= 1

    print(counts, dist)

    return dist


def test_getRearrangedDist():
    assert getRearrangedDist("vrvbvg") == 33
    assert getRearrangedDist("groovyyoyo") == 55
    assert getRearrangedDist("roygbvroygbvroygbv") == 103


def main() -> None:
    test_getRearrangedDist()
    getRearrangedDist(get_input())


if __name__ == "__main__":
    main()
