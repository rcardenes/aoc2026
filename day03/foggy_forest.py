#!/usr/bin/env python

from typing import TextIO, final
from collections.abc import Sequence
from collections import Counter
from operator import itemgetter
import sys

@final
class Map:
    def __init__(self, rows: Sequence[str]):
        self.rows = rows
        self.width = len(rows[0])
        self.height = len(rows)

    def find_squares_at(self, x: int, y: int) -> int:
        top_row = self.rows[y]
        if top_row[x] == '.':
            return 0

        xdelta = x+1
        ydelta = y+1
        found = 0
        while (xdelta < self.width) and (ydelta < self.height):
            bottom_row = self.rows[ydelta]
            found += bottom_row[xdelta] == '#' and bottom_row[x] == '#' and top_row[xdelta] == '#'
            xdelta +=1
            ydelta +=1

        return found

    def find_all_squares(self) -> int:
        return sum([self.find_squares_at(col, row) for col in range(self.height)
                                                   for row in range(self.height)])

def read_input(source: TextIO) -> Map:
    raw = source.read().strip().split()
    map = Map(raw)

    return map

def main(source: TextIO):
    map = read_input(source)
    print("First problem: ", map.find_all_squares())

if __name__ == '__main__':
    main(sys.stdin)
