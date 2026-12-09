import sys


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        parts = arg.split(":")
        name = parts[0]
        quantity = int(parts[1])
        inventory[name] = quantity
        i += 1
    print(inventory)


if __name__ == "__main__":
    main()
