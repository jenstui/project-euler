def nth(l, i):
    return l[i - 1]


def main():
    suite = "".join([str(x) for x in range(1, 10000000)])

    i = 1
    k = 1
    while i <= 1_000_000:
        k *= int(nth(suite, i))
        i *= 10

    print(k)


if __name__ == "__main__":
    main()
