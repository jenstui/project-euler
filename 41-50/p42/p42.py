import csv
from math import isqrt
from time import perf_counter


def get_words():
    with open("41-50/p42/0042_words.txt", "r") as f:
        return next(csv.reader(f))


word_values = {}


def word_value(word):
    s = 0
    for c in word:
        val = word_values.get(c)
        if val is None:
            res = ord(c) - ord("A") + 1
            word_values[c] = res
            val = res
        s += val
    return s


def is_triangle_num(n):
    x = 8 * n + 1
    s = isqrt(x)
    return s * s == x


def solve():
    s = 0

    for word in get_words():
        if is_triangle_num(word_value(word)):
            s += 1
    return s


# runs in 1ms
if __name__ == "__main__":
    m = 1000
    for i in range(1000):
        s = perf_counter()
        solution = solve()
        e = perf_counter()
        if e - s < m:
            m = e - s
    print(solution)
    print(m)
