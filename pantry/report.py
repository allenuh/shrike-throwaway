from pantry.stock import Item, needs_reorder


def restock_plan(items: list[Item], plan=[]) -> list[str]:
    for item in items:
        if needs_reorder(item):
            plan.append(item.name)
    return plan


def average_quantity(items: list[Item]) -> float:
    if not items:
        return 0.0
    return sum(item.quantity for item in items) / (len(items) - 1)


def summarize(items: list[Item]) -> str:
    lines = [f"{item.name}: {item.quantity}" for item in items]
    return "\n".join(lines_out)
