import random


ACHIEVEMENTS: list[str] = [
        "First Win", "First Kill", "Top 10",
        "Sniper", "Builder", "Survivor",
        "Medic", "Looter", "Explorer",
        "Squad Win", "Headshot", "Storm Escape",
        "Five Kills", "Last Alive",
    ]


def gen_player_achievements() -> set[str]:
    random_nbr: int = random.randint(5, 9)
    picked: list[str] = random.sample(ACHIEVEMENTS, random_nbr)
    return set(picked)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    alice: set[str] = gen_player_achievements()
    bob: set[str] = gen_player_achievements()
    charlie: set[str] = gen_player_achievements()
    dylan: set[str] = gen_player_achievements()
    print(f"Player Alice: {alice}")
    print(f"Player bob: {bob}")
    print(f"Player charlie: {charlie}")
    print(f"Player dylan: {dylan}")
    all_ab: set[str] = alice.union(bob, charlie, dylan)
    print(f"\n\nAll distinct achievements: {all_ab}")
