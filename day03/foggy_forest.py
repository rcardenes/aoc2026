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
        "Find the number of squares found with top-left corner at (x, y)"
        top_row = self.rows[y]
        if top_row[x] == '.':
            return 0

        xdelta = x+1
        ydelta = y+1
        found = 0

        while (xdelta < self.width) and (ydelta < self.height):
            bottom_row = self.rows[ydelta]
            found += (bottom_row[xdelta] + bottom_row[x] + top_row[xdelta]) == '###'
            xdelta +=1
            ydelta +=1


        return found

    def find_rotated_squares_at(self, x: int, y: int) -> int:
        "Find the number of squares found with top-left corner at (x, y)"
        if self.rows[y][x] == '.':
            return 0

        delta = 1
        found = 0
        not_out_of_bounds = True

        while not_out_of_bounds:
            not_out_of_bounds = False
            r = 0
            while r < delta:
                tr = (x + delta - r, y + r)
                bl = (x - r, y + delta - r)
                br = (bl[0] + delta - r, bl[1] + r)

                if all(c >= 0 for c in tr + bl + br):
                    try:
                        found += (self.rows[tr[1]][tr[0]] + self.rows[bl[1]][bl[0]] + self.rows[br[1]][br[0]]) == '###'
                        not_out_of_bounds = True
                    except IndexError:
                        ...
                r += 1
            delta +=1


        return found

    def find_all_squares(self, rotated: bool=False) -> int:
        "Find all squares in this particular map"
        mth = self.find_rotated_squares_at if rotated else self.find_squares_at
        return sum([mth(col, row) for col in range(self.height)
                                  for row in range(self.height)])

def read_input(source: TextIO) -> Map:
    raw = source.read().strip().split()
    map = Map(raw)

    return map

def main(source: TextIO):
    map = read_input(source)
    print("First problem: ", map.find_all_squares())
    print("Second problem: ", map.find_all_squares(rotated=True))

if __name__ == '__main__':
    main(sys.stdin)
