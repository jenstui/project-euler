from math import prod


def is_right_angle(a, b, c):
    return c * c == a * a + b * b


def num_of_solutions(p):
    s = set()
    for c in range(1, p // 2):
        for b in range(1, c):
            for a in range(1, b):
                triplet = (a, b, c)
                if sum(triplet) == p and is_right_angle(*triplet):
                    s.add(prod(triplet))
    return len(s)


def main():
    maxi = 0
    for i in range(120, 121):
        maxi = max(maxi, num_of_solutions(i))
    print(maxi)


if __name__ == "__main__":
    main()
