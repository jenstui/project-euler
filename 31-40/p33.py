def main():
    for num in range(10, 100):
        for denom in range(10, 100):
            if num == denom:
                continue
            if num & 1 == 0 and denom & 1 == 0:
                continue
            if num % denom == 0:
                print(f"{num} / {denom}")


if __name__ == "__main__":
    main()
