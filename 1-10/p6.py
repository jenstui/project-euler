def sum_of_squares(limit):
    s = 0
    for i in range(1, limit + 1):
        s += i * i
    return s

def square_of_sum(limit):
    s = 0
    for i in range(1, limit + 1):
        s += i
    return s * s

print(abs(sum_of_squares(100) - square_of_sum(100)))