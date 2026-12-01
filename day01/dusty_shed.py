#!/usr/bin/env python

from typing import TextIO
from collections.abc import Sequence
from collections import Counter
from operator import itemgetter
import sys

def read_input(source: TextIO) -> Sequence[int]:
    return tuple(int(l.strip()) for l in source.readlines())

def first_problem(inp: Sequence[tuple[int, int]]):
    wanted = inp[-3:]
    print("Product of 3 most common IDs:", wanted[0][0] * wanted[1][0] * wanted[2][0])

def second_problem(inp: Sequence[tuple[int, int]]):
    wanted = inp[:3]
    print("Product of 3 least common IDs:", wanted[0][0] * wanted[1][0] * wanted[2][0])

def main(source: TextIO):
    inp = read_input(source)
    count = Counter(inp)
    srt = sorted(count.items(), key=itemgetter(1))
    first_problem(srt)
    second_problem(srt)

if __name__ == '__main__':
    main(sys.stdin)
