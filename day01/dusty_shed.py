#!/usr/bin/env python

from typing import TextIO
from collections.abc import Sequence
from collections import Counter
from operator import itemgetter
import sys

def read_input(source: TextIO) -> Sequence[int]:
    return tuple(int(l.strip()) for l in source.readlines())

def first_problem(inp: Sequence[int]):
    count = Counter(inp)
    srt = sorted(count.items(), key=itemgetter(1))[-3:]
    print("Product of 3 most common IDs:", srt[0][0] * srt[1][0] * srt[2][0])


def main(source: TextIO):
    inp = read_input(source)
    first_problem(inp)

if __name__ == '__main__':
    main(sys.stdin)
