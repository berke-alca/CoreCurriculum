import sys


def show_args() -> None:
    total: int = len(sys.argv)
    counter: int = 1
    if total <= 1:
        print("No arguments provided!")
        print(f"Total arguments: {total}")
    else:
        print(f"Arguments received: {total - 1}")
        while counter < total:
            print(f"Argument {counter}: {sys.argv[counter]}")
            counter += 1
        print(f"Total arguments: {total}")


print("=== Command Quest ===")
print(f"Program name: {sys.argv[0]}")
show_args()
