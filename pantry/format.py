from pantry.stock import Item


def label(item: Item) -> str:
    return f"{item.name.title()} ({item.quantity} units)"


def labels(items: list[Item]) -> list[str]:
    return [label(item) for item in items]
