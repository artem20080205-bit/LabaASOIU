"""Консольная оболочка рефакторинга РК-1, вариант 14А."""

from data import sample_data
from queries import query_1, query_2, query_3


def main():
    cds, libraries, links = sample_data()
    results = (
        ("А1. Все диски с сортировкой по библиотекам",
         query_1(cds, libraries)),
        ("А2. Библиотеки по суммарной длительности, мин",
         query_2(cds, libraries)),
    )
    for title, rows in results:
        print(title)
        for first, second in rows:
            print(f"  {first} | {second}")
        print()

    print('А3. Библиотеки со словом "библиотека" и их диски')
    for library_name, titles in query_3(cds, libraries, links).items():
        print(f"  {library_name} | {'; '.join(titles)}")


if __name__ == "__main__":
    main()
