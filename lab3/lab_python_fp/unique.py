class Unique:
    """Выдаёт первые появления значений в порядке входной последовательности."""

    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.pop("ignore_case", False)
        if kwargs:
            raise TypeError(f"Неизвестные параметры: {', '.join(kwargs)}")
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            key = item.casefold() if self.ignore_case and isinstance(item, str) else item
            if key not in self.seen:
                self.seen.add(key)
                return item
        raise StopIteration


if __name__ == "__main__":
    words = ["a", "A", "b", "B", "a"]
    print(list(Unique(words)))
    print(list(Unique(words, ignore_case=True)))
    print(list(Unique(number % 3 for number in range(9))))
