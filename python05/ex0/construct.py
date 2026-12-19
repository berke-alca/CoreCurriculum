import sys


def laborcheck():
    if sys.prefix == sys.base_prefix:
        print("normales python")
    else:
        print("venv python laueft")
