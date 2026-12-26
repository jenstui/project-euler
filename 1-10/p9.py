def solve():
    TARGET = 1000
    answer = None

    for a in range(TARGET):
        for b in range(a + 1, TARGET):
            for c in range(b + 1, TARGET):
                if a * a + b * b == c * c and a + b + c == TARGET:
                    print(a, b, c)
                    answer = a * b * c
    return answer


def main():
    ans = solve()
    print(ans)


if __name__ == "__main__":
    main()
