def field(items, *args):
    """Выдаёт значения одного поля или словари из нескольких полей."""
    if not args:
        raise ValueError("Укажите хотя бы один ключ")

    for item in items:
        selected = {key: item[key] for key in args if item.get(key) is not None}
        if selected:
            yield selected[args[0]] if len(args) == 1 else selected


if __name__ == "__main__":
    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван для отдыха", "price": None, "color": "black"},
        {"title": None, "price": None},
    ]
    print(list(field(goods, "title")))
    print(list(field(goods, "title", "price")))
