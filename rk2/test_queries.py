"""Три модульных теста: по одному на каждый запрос А."""

import unittest

from models import CD, Library, CDLibrary
from queries import query_1, query_2, query_3


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.libraries = [
            Library(1, "Южная библиотека"),
            Library(2, "Архивная БИБЛИОТЕКА"),
            Library(3, "Фонотека"),
            Library(4, "Пустая библиотека"),
        ]
        self.cds = [
            CD(1, "Рок", 35, 1),
            CD(2, "Альбом", 15, 2),
            CD(3, "Джаз", 55, 1),
            CD(4, "Классика", 65, 3),
            CD(5, "Рок", 20, 999),
        ]
        self.links = [
            CDLibrary(1, 2), CDLibrary(2, 1), CDLibrary(2, 2),
            CDLibrary(3, 3), CDLibrary(4, 1),
        ]

    def test_query_1(self):
        self.assertEqual(query_1(self.cds, self.libraries), [
            ("Альбом", "Архивная БИБЛИОТЕКА"),
            ("Классика", "Фонотека"),
            ("Рок", "Южная библиотека"),
            ("Джаз", "Южная библиотека"),
        ])
        self.assertEqual(query_1([], self.libraries), [])

    def test_query_2(self):
        self.assertEqual(query_2(self.cds, self.libraries), [
            ("Южная библиотека", 90),
            ("Фонотека", 65),
            ("Архивная БИБЛИОТЕКА", 15),
            ("Пустая библиотека", 0),
        ])
        self.assertEqual(query_2(self.cds, []), [])

    def test_query_3(self):
        self.assertEqual(query_3(self.cds, self.libraries, self.links), {
            "Южная библиотека": ["Альбом", "Классика"],
            "Архивная БИБЛИОТЕКА": ["Рок", "Альбом"],
            "Пустая библиотека": [],
        })
        self.assertEqual(query_3(self.cds, [], self.links), {})


if __name__ == "__main__":
    unittest.main()
