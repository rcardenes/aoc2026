#!/usr/bin/env python

from typing import TextIO
from collections import Counter, defaultdict
from operator import itemgetter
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

def second_problem(inp: str, map: dict[tuple[str, str], int]):
    movements_left = Counter(inp)
    waypoint_priority: dict[str, list[str]] = defaultdict(list)
    for (a, b), _ in sorted(map.items(), key=itemgetter(1), reverse=True):
        waypoint_priority[a].append(b)
    current = 'r'
    distance = 0
    while len(movements_left) > 0:
        for wp in waypoint_priority[current]:
            if wp in movements_left:
                distance += map[(current, wp)]
                movements_left[wp] -= 1
                if movements_left[wp] == 0:
                    del movements_left[wp]
                current = wp
                break
    print("Max distance:", distance)

def build_distance_map(seq: str) -> dict[tuple[str, str], int]:
    indices = list(enumerate(seq))
    map: dict[tuple[str, str], int] = {}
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
    second_problem(inp, distance_map)

if __name__ == '__main__':
    main(sys.stdin)
