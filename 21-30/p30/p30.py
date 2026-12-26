def digits_from_num(num):
    out = []
    while num != 0:
        num, r = divmod(num, 10)
        out.insert(0, r)
    return out


def fifth(x):
    return x * x * x * x * x


mem = {x: fifth(x) for x in range(100000)}


def sum_of_fifth(digits):
    return sum(mem[x] for x in digits)


def solve():
    s = 0
    for num in range(2, 999_999):
        if num == sum_of_fifth(digits_from_num(num)):
            s += num
    return s


def main():
    ans = solve()
    print(ans)


if __name__ == "__main__":
    main()
