import sys


def list_create() -> None:
    scores: list[int] = []
    len_list: int = len(sys.argv)
    start: int = 1
    while start < len_list:
        try:
            scores.append(int(sys.argv[start]))
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[start]}'")
        start += 1
    if len(scores) == 0:
        print("No scores provided. Usage: python3 ft_score_analytics.py "
              "<score1> <score2> ...")
        return
    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {sum(scores)}")
    print(f"Average score: {sum(scores) / len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    list_create()
