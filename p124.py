def product(l):
    k = 1
    for i in l:
        k *= i
    return k


def unique_prime_factors(n):
    i = 2
    factors = set()
    while i * i <= n:
        if n % i:
            i += 1
        else:
            n //= i
            factors.add(i)
    if n > 1:
        factors.add(n)
    return list(factors)


def rad(x):
    return product(unique_prime_factors(x))


def E(rads, k):
    return rads[k - 1][0]


def main():
    rads = []
    for i in range(1, 100_001):
        rads.append((i, rad(i)))

    rads = sorted(rads, key=lambda x: x[1])

    print(E(rads, 10_000))


if __name__ == "__main__":
    main()
