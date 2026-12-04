"""Solution for day 3 of Advent of Code 2026, by david."""

from typing import Any


def main_part_one(problem_input: str) -> Any:
    forest = [list(line) for line in problem_input.strip().splitlines()]
    squares = 0
    for i, row in enumerate(forest):
        for j, pos in enumerate(row):
            if pos == "#":
                try:
                    for index, right_forest in enumerate(row[j + 1 :]):
                        if right_forest == "#":
                            if (
                                forest[i + index + 1][j] == "#"
                                and forest[i + index + 1][j + index + 1] == "#"
                            ):
                                squares += 1
                except:
                    print("out of bound")
    return squares


def main_part_two(problem_input: str) -> Any:

    forest = [list(line) for line in problem_input.strip().splitlines()]
    rows = len(forest)
    cols = len(forest[0])
    squares = 0

    for i, row in enumerate(forest):
        for j, pos in enumerate(row):
            if pos == "#":
                for di, row2 in enumerate(forest[i:]):
                    r2 = i + di
                    for dj, pos2 in enumerate(row2[j + 1 :]):
                        if pos2 == "#":
                            c2 = j + 1 + dj

                            dr = r2 - i
                            dc = c2 - j

                            r3, c3 = i + dc, j - dr
                            r4, c4 = r2 + dc, c2 - dr

                            if (
                                0 <= r3 < rows
                                and 0 <= c3 < cols
                                and 0 <= r4 < rows
                                and 0 <= c4 < cols
                            ):
                                if forest[r3][c3] == "#" and forest[r4][c4] == "#":
                                    squares += 1

    return squares


# def main(problem_input: str) -> Any:
#    return
