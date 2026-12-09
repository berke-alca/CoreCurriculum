import sys


def parse_inventory() -> dict[str, int]:
    inventory: dict[str, int] = {}
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        parts = arg.split(":")
        if len(parts) != 2 or parts[0] == "":
            print(f"Error - invalid parameter '{arg}'")
        elif parts[0] in inventory:
            print(f"Redundant item '{parts[0]}' - discarding")
        else:
            name = parts[0]
            try:
                inventory[name] = int(parts[1])
            except ValueError as e:
                print(f"Quantity error for '{name}': {e}")
        i += 1
    return inventory


def get_percent(quantity: int, total: int) -> float:
    return round(quantity / total * 100, 1)


def get_most(inventory: dict[str, int], items: list[str]) -> str:
    most = items[0]
    i = 1
    while i < len(items):
        if inventory[items[i]] > inventory[most]:
            most = items[i]
        i += 1
    return most


def get_least(inventory: dict[str, int], items: list[str]) -> str:
    least = items[0]
    i = 1
    while i < len(items):
        if inventory[items[i]] < inventory[least]:
            least = items[i]
        i += 1
    return least


# ========== here r the print thingss ==========

def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory()
    items = list(inventory.keys())
    total = sum(inventory.values())

    print(f"Got inventory: {inventory}")
    print(f"Item list: {items}")
    print(f"Total quantity of the {len(items)} items: {total}")

    if total > 0:
        i = 0
        while i < len(items):
            percent = get_percent(inventory[items[i]], total)
            print(f"Item {items[i]} represents {percent}%")
            i += 1

    if len(items) > 0:
        most = get_most(inventory, items)
        least = get_least(inventory, items)
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity "
              f"{inventory[least]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()