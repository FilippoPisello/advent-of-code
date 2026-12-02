"""Solution for day 2 of Advent of Code 2026, by david."""

from typing import Any
from collections import defaultdict


def main_part_one(problem_input: str) -> Any:

    program = list(problem_input)
    waipoints = list("oygbvr")
    total_distance = 0
    for i in program:
        distance = 0
        found = 0
        while found == 0:
            loc = waipoints.pop(0)
            waipoints.append(loc)
            distance += 1
            if i == loc:
                total_distance += distance
                found = 1
    return total_distance


def main_part_two(problem_input: str) -> Any:

    program = list(problem_input)
    waipoints = list("oygbvr")
    waipoints_inverted = list("rvbgyo")
    program_dict = defaultdict(int)
    total_distance = 0
    new_program = []

    for i in program:
        program_dict[i] += 1

    for j in waipoints_inverted:
        new_program.extend([j] * program_dict[j])

    for i in new_program:
        distance = 0
        found = 0
        while found == 0:
            loc = waipoints.pop(0)
            waipoints.append(loc)
            distance += 1
            if i == loc:
                total_distance += distance
                found = 1
    return total_distance

    return


# def main(problem_input: str) -> Any:
#    return
