from operator import itemgetter


class Book:
    def __init__(self, id, title, price, shop_id):
        self.id = id
        self.title = title
        self.price = price
        self.shop_id = shop_id


class Shop:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class BookShop:
    def __init__(self, shop_id, book_id):
        self.shop_id = shop_id
        self.book_id = book_id


def get_one_to_many(shops, books):
    return [
        (b.title, b.price, s.name)
        for s in shops
        for b in books
        if b.shop_id == s.id
    ]


def get_many_to_many(shops, books, books_shops):
    many_to_many_temp = [
        (s.name, bs.shop_id, bs.book_id)
        for s in shops
        for bs in books_shops
        if s.id == bs.shop_id
    ]
    return [
        (b.title, b.price, shop_name)
        for shop_name, shop_id, book_id in many_to_many_temp
        for b in books
        if b.id == book_id
    ]


def task_g1(shops, one_to_many):
    res = {}
    for s in shops:
        if s.name.startswith('А'):
            s_books = [title for title, _, shop_name in one_to_many if shop_name == s.name]
            res[s.name] = s_books
    return res


def task_g2(shops, one_to_many):
    res_unsorted = []
    for s in shops:
        s_books = list(filter(lambda i: i[2] == s.name, one_to_many))
        if len(s_books) > 0:
            s_prices = [price for _, price, _ in s_books]
            res_unsorted.append((s.name, max(s_prices)))
    return sorted(res_unsorted, key=itemgetter(1), reverse=True)


def task_g3(many_to_many):
    return sorted(many_to_many, key=itemgetter(2))


def main():
    shops = [
        Shop(1, 'Академкнига'),
        Shop(2, 'Альпина-Букс'),
        Shop(3, 'Библио-Глобус'),
        Shop(11, 'Абзац'),
        Shop(22, 'Буквоед'),
    ]

    books = [
        Book(1, 'Чистый код', 1200, 1),
        Book(2, 'Изучаем C++', 2500, 2),
        Book(3, 'Совершенный код', 1800, 3),
        Book(4, 'Паттерны проектирования', 1500, 3),
        Book(5, 'Алгоритмы и структуры данных', 950, 3),
    ]

    books_shops = [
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

    one_to_many = get_one_to_many(shops, books)
    many_to_many = get_many_to_many(shops, books, books_shops)

    print('Вариант запросов Г, Вариант предметной области 16')
    print('\nЗадание Г1')
    print(task_g1(shops, one_to_many))

    print('\nЗадание Г2')
    print(task_g2(shops, one_to_many))

    print('\nЗадание Г3')
    print(task_g3(many_to_many))


if __name__ == '__main__':
    main()
