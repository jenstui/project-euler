def solve():
    hashset = set()
    s = 0
    for a in range(2, 101):
        for b in range(2, 101):
            res = a**b
            if res not in hashset:
                hashset.add(res)
                s += 1
    print(s)


if __name__ == "__main__":
    solve()
