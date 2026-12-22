from random import randint


def gen_random(num_count, begin, end):
    """Выдаёт num_count случайных целых чисел, включая обе границы."""
    for _ in range(num_count):
        yield randint(begin, end)


if __name__ == "__main__":
    print(list(gen_random(5, 1, 3)))
