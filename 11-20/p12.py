from math import isqrt


def sum_seq(n: int) -> int:
    return n * (n + 1) // 2


def triangle_nums():
    s = 1
    while True:
        yield sum_seq(s)
        s += 1


cache = {}


def factors_list_length(n: int) -> int:
    if n in cache:
        return cache[n]

    s = 0
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            s += 1 if i * i == n else 2
    cache[n] = s

    return s


for i, n in enumerate(triangle_nums()):
    factors = factors_list_length(n)
    if factors > 500:
        print(n, factors)
        break
