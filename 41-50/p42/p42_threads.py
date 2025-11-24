import csv
import threading
from math import isqrt
from time import perf_counter


def get_words():
    with open("41-50/p42/0042_words.txt", "r") as f:
        for row in csv.reader(f):
            return row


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


def segment_buf(buf, n):
    size = (len(buf) + n - 1) // n
    return [buf[i : i + size] for i in range(0, len(buf), size)]


results = [0] * 4


def compute_words(words, idx):
    s = 0
    for word in words:
        if is_triangle_num(word_value(word)):
            s += 1
    results[idx] += s


def solve():
    words = get_words()

    work = segment_buf(words, 4)
    threads = []

    for i, segment in enumerate(work):
        t = threading.Thread(target=compute_words, args=(segment, i))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    return sum(results)


# runs in 1ms
if __name__ == "__main__":
    m = 1000
    for i in range(1000):
        results = [0] * 4
        s = perf_counter()
        solution = solve()
        e = perf_counter()
        if e - s < m:
            m = e - s
    print(solution)
    print(m)
