"""Запросы варианта 14А, выделенные из программы РК-1."""


def query_1(cds, libraries):
    """Пары диск–библиотека по связи один-ко-многим."""
    return sorted(
        [(cd.title, library.name)
         for cd in cds
         for library in libraries
         if cd.library_id == library.id],
        key=lambda row: row[1],
    )


def query_2(cds, libraries):
    """Сумма длительностей по каждой библиотеке, по убыванию."""
    totals = [
        (library.name, sum(cd.duration for cd in cds
                           if cd.library_id == library.id))
        for library in libraries
    ]
    return sorted(totals, key=lambda row: row[1], reverse=True)


def query_3(cds, libraries, links):
    """Библиотеки с искомым фрагментом названия и связи многие-ко-многим."""
    return {
        library.name: [
            cd.title for link in links for cd in cds
            if link.library_id == library.id and link.cd_id == cd.id
        ]
        for library in libraries
        if "библиотека" in library.name.lower()
    }
