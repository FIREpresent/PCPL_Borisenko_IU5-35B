import unittest
from rk1_refactored import (
    Book,
    Shop,
    BookShop,
    get_one_to_many,
    get_many_to_many,
    task_g1,
    task_g2,
    task_g3,
)


class TestRK1Queries(unittest.TestCase):
    def setUp(self):
        self.shops = [
            Shop(1, 'Академкнига'),
            Shop(2, 'Альпина-Букс'),
            Shop(3, 'Библио-Глобус'),
            Shop(11, 'Абзац'),
            Shop(22, 'Буквоед'),
        ]

        self.books = [
            Book(1, 'Чистый код', 1200, 1),
            Book(2, 'Изучаем C++', 2500, 2),
            Book(3, 'Совершенный код', 1800, 3),
            Book(4, 'Паттерны проектирования', 1500, 3),
            Book(5, 'Алгоритмы и структуры данных', 950, 3),
        ]

        self.books_shops = [
            BookShop(1, 1),
            BookShop(2, 2),
            BookShop(3, 3),
            BookShop(3, 4),
            BookShop(3, 5),
            BookShop(11, 1),
            BookShop(22, 2),
            BookShop(1, 3),
            BookShop(11, 4),
            BookShop(22, 5),
        ]

        self.one_to_many = get_one_to_many(self.shops, self.books)
        self.many_to_many = get_many_to_many(self.shops, self.books, self.books_shops)

    def test_task_g1(self):
        expected = {
            'Академкнига': ['Чистый код'],
            'Альпина-Букс': ['Изучаем C++'],
            'Абзац': [],
        }
        self.assertEqual(task_g1(self.shops, self.one_to_many), expected)

    def test_task_g2(self):
        expected = [
            ('Альпина-Букс', 2500),
            ('Библио-Глобус', 1800),
            ('Академкнига', 1200),
        ]
        self.assertEqual(task_g2(self.shops, self.one_to_many), expected)

    def test_task_g3(self):
        expected = [
            ('Чистый код', 1200, 'Абзац'),
            ('Паттерны проектирования', 1500, 'Абзац'),
            ('Чистый код', 1200, 'Академкнига'),
            ('Совершенный код', 1800, 'Академкнига'),
            ('Изучаем C++', 2500, 'Альпина-Букс'),
            ('Совершенный код', 1800, 'Библио-Глобус'),
            ('Паттерны проектирования', 1500, 'Библио-Глобус'),
            ('Алгоритмы и структуры данных', 950, 'Библио-Глобус'),
            ('Изучаем C++', 2500, 'Буквоед'),
            ('Алгоритмы и структуры данных', 950, 'Буквоед'),
        ]
        self.assertEqual(task_g3(self.many_to_many), expected)


if __name__ == '__main__':
    unittest.main()
