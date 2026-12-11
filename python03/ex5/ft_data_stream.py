import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = ["run", "eat", "sleep", "grab", "move", "climb", "swim",
               "use", "release"]
    running = True
    while running:
        yield (random.choice(players), random.choice(actions))


def main() -> None:
    print("=== Game Data Stream Processor ===")
    gen = gen_event()
    i = 0
    while i < 1000:
        event = next(gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")
        i += 1
    j = 0
    list1: list[tuple[str, str]] = []
    while j < 10:
        list1.append(next(gen))
        j += 1
    print(f"Built list of 10 events {list1}")


if __name__ == "__main__":
    main()
