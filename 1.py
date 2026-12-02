# Advent of Code - Day 1
import heapq
import math

from aoc import get_input


def findMostOrLeastCommon(most=True):
    ids = [int(x) for x in get_input().splitlines()]
    freq = [0] * 1000
    for num in ids:
        freq[num] += 1
    res = []
    for num, count in enumerate(freq):
        if count == 0:
            continue
        if not most:
            count = -count
        if len(res) < 3:
            heapq.heappush(res, (count, num))
        else:
            if num > res[0][0]:
                heapq.heappushpop(res, (count, num))

    print(res)
    return math.prod([x[1] for x in res])


def part1():
    return findMostOrLeastCommon()


def part2():
    return findMostOrLeastCommon(False)


def main() -> None:
    print(f"Part 1: {part1()}")
    print(f"Part 2: {part2()}")


if __name__ == "__main__":
    main()
