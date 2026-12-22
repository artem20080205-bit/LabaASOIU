import argparse
import json
from pathlib import Path

if __package__:
    from .cm_timer import cm_timer_1
    from .gen_random import gen_random
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from gen_random import gen_random
    from print_result import print_result
    from unique import Unique


@print_result
def f1(rows):
    return sorted(Unique((row["job-name"] for row in rows), ignore_case=True), key=str.casefold)


@print_result
def f2(names):
    return list(filter(lambda name: name.casefold().startswith("программист"), names))


@print_result
def f3(names):
    return list(map(lambda name: f"{name} с опытом Python", names))


@print_result
def f4(names):
    salaries = gen_random(len(names), 100_000, 200_000)
    return [f"{name}, зарплата {salary} руб." for name, salary in zip(names, salaries)]


def main():
    parser = argparse.ArgumentParser(description="Обработка списка вакансий")
    parser.add_argument("path", type=Path, help="путь к файлу JSON")
    args = parser.parse_args()
    with args.path.open(encoding="utf-8") as source:
        rows = json.load(source)
    with cm_timer_1():
        f4(f3(f2(f1(rows))))


if __name__ == "__main__":
    main()
