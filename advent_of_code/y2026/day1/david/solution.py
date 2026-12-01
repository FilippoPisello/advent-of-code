"""Solution for day 1 of Advent of Code 2026, by david."""

from typing import Any
from collections import defaultdict


def main_part_one(problem_input: str) -> Any:

    crates = problem_input.splitlines()
    crates_dict = defaultdict(int)
    for crate in crates:
        crates_dict[crate] += 1

    sorted_crates = sorted(crates_dict, key=crates_dict.get, reverse=True)  # type: ignore

    value = int(sorted_crates[0]) * int(sorted_crates[1]) * int(sorted_crates[2])

    return value


def main_part_two(problem_input: str) -> Any:

    crates = problem_input.splitlines()
    crates_dict = defaultdict(int)
    for crate in crates:
        crates_dict[crate] += 1

    sorted_crates = sorted(crates_dict, key=crates_dict.get, reverse=False)  # type: ignore

    value = int(sorted_crates[0]) * int(sorted_crates[1]) * int(sorted_crates[2])

    return value


# def main(problem_input: str) -> Any:
#    return
