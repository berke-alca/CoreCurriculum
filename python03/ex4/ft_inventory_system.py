import sys


def parsing() -> dict[str, int]:
    inventory: dict[str, int] = {}
    i = 1
    while i < len(sys.argv):
        parts = sys.argv[i].split(":")
        if len(parts) != 2 or parts[0] == "":
            print(f"Error - invalid parameter '{sys.argv[i]}'")
        elif parts[0] in inventory:
            print(f"Redundant item '{parts[0]}' - discarding")
        else:
            try:
                inventory[parts[0]] = int(parts[1])
            except ValueError as e:
                print(f"Quantity error for '{parts[0]}': {e}")
        i += 1
    return inventory


def get_least(inventory: dict[str, int]) -> str:
    items = list(inventory.keys())
    least = items[0]
    i = 1
    while i < len(items):
        if inventory[items[i]] < inventory[least]:
            least = items[i]
        i += 1
    return least


def get_most(inventory: dict[str, int]) -> str:
    items = list(inventory.keys())
    least = items[0]
    i = 1
    while i < len(items):
        if inventory[items[i]] > inventory[least]:
            least = items[i]
        i += 1
    return least


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parsing()
    print(f"Got inventory: {inventory}")
    items = list(inventory.keys())
    print(f"Item list: {items}")
    length = len(inventory)
    summe = sum(inventory.values())
    print(f"Total quantity of the {length} items: {summe}")
    i = 0
    if summe > 0:
        i = 0
        while i < length:
            calc = round(inventory[items[i]] / summe * 100, 1)
            print(f"Item {items[i]} represents {calc}%")
            i += 1
    if length > 0:
        most = get_most(inventory)
        least = get_least(inventory)
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")
    inventory.update({"new_sword": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
