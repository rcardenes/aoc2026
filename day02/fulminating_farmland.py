#!/usr/bin/env python

from typing import TextIO
import sys

waypoint_sequence = "roygbv"

def read_input(source: TextIO) -> str:
    return source.read().strip()

def first_problem(inp: str, map: dict[tuple[str, str], int]):
    distance = 0
    current = 'r'
    for wp in inp:
        distance += map[(current, wp)]
        current = wp
    print("Total distance:", distance)

def second_problem(inp: str):
    print("2nd: not implemented")

def build_distance_map(seq: str) -> dict[tuple[str, str], int]:
    indices = list(enumerate(seq))
    map = {}
    for i, wp in indices:
        map[(wp, wp)] = 6
        for (ind, dest) in indices:
            if dest != wp:
                diff = ind - i
                map[(wp, dest)] = diff if diff > 0 else (diff + 6)
    return map

def main(source: TextIO):
    distance_map = build_distance_map(waypoint_sequence)
    inp = read_input(source)
    first_problem(inp, distance_map)
    second_problem(inp)

if __name__ == '__main__':
    main(sys.stdin)
