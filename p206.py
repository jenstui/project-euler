from math import ceil, floor, sqrt


def main():
    idxs = [i for i in range(0, 19, 2)]
    target = "1_2_3_4_5_6_7_8_9_0"
    for i in range(
        floor(sqrt(1121314151617181910)), ceil(sqrt(1929394959697989990)), 10
    ):
        if i * i & 1 == 1:
            continue
        str_i = str(i * i)
        if len(str_i) < len(target):
            continue
        if any(str_i[n] != target[n] for n in idxs):
            continue
        print(i)


if __name__ == "__main__":
    main()
