def field(items, *args):
    assert len(args) > 0
    for item in items:
        if len(args) == 1:
            if item.get(args[0]) is not None:
                yield item[args[0]]
        else:
            result = {key: item[key] for key in args if item.get(key) is not None}
            if result:
                yield result


if __name__ == "__main__":
    goods = [{"title": "Ковер", "price": 2000}, {"title": "Диван", "price": None}]
    print(list(field(goods, "title")))
    print(list(field(goods, "title", "price")))
