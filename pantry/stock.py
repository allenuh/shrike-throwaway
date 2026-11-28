from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    quantity: int
    reorder_level: int


def needs_reorder(item: Item) -> bool:
    return item.quantity <= item.reorder_level


def total_units(items: list[Item]) -> int:
    return sum(item.quantity for item in items)
