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
    print(f"Player Alice: {alice}\n")
    print(f"Player bob: {bob}\n")
    print(f"Player charlie: {charlie}\n")
    print(f"Player dylan: {dylan}\n")
    all_union: set[str] = alice.union(bob, charlie, dylan)
    print(f"\n\nAll distinct achievements: {all_union}\n")
    all_intersection = alice.intersection(bob, charlie, dylan)
    print(f"Common achievements: {all_intersection}\n")
    alice_alone = alice.difference(bob, dylan, charlie)
    bob_alone = bob.difference(alice, dylan, charlie)
    dylan_alone = dylan.difference(bob, alice, charlie)
    charlie_alone = charlie.difference(bob, dylan, alice)
    print(f"Only Alice has {alice_alone}")
    print(f"Only Bob has {bob_alone}")
    print(f"Only Dylan has {dylan_alone}")
    print(f"Only Charlie has {charlie_alone}\n")

    all_achievements: set[str] = set(ACHIEVEMENTS)
    alice_difference: set[str] = all_achievements.difference(alice)
    bob_difference: set[str] = all_achievements.difference(bob)
    charlie_difference: set[str] = all_achievements.difference(charlie)
    dylan_difference: set[str] = all_achievements.difference(dylan)

    print(f"Alice is missing: {alice_difference}")
    print(f"Bob is missing: {bob_difference}")
    print(f"Charlie is missing: {charlie_difference}")
    print(f"Dylan is missing: {dylan_difference}")
