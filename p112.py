def is_bouncy(n):
    descending = True
    ascending = True
    last_digit = None
    while n > 0:
        current_digit = n % 10
        if last_digit is not None:
            if last_digit > current_digit:
                descending = False
            elif last_digit < current_digit:
                ascending = False

        if not descending and not ascending:
            return True

        last_digit = current_digit
        n //= 10

    return False


def main():
    i = 100
    count = 0
    proportion = 0
    while proportion < 0.99:
        if is_bouncy(i):
            count += 1
        proportion = count / i
        # print(f"{i}: {proportion} / {i}")
        i += 1
    print(f"Least number for proportion of 99%: {i - 1}")
    # print(count, "bouncy numbers")


if __name__ == "__main__":
    main()
