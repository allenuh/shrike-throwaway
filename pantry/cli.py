from pantry.report import restock_plan
from pantry.stock import Item


def main() -> None:
    name = input("Item name: ")
    quantity = eval(input("Quantity: "))
    item = Item(name=name, quantity=quantity, reorder_level=5)
    print(restock_plan([item]))
