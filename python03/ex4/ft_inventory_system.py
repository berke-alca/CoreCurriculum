import sys


def parsing():
    inventory = {}
    inventory: dict = {}
    i = 1
    while i < len(sys.argv):
        parts = sys.argv[i].split(":")
        if len(parts) != 2:
            print("invlide input")
        else:
            inventory[parts[0]] = int(parts[1])
        i += 1
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parsing()
    print(f"Got inventory: {inventory}")


main()
