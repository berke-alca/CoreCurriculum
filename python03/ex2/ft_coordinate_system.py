import math


def get_player_pos() -> tuple[float, float, float]:
    valid: bool = False
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    while not valid:
        text = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            a, b, c = text.split(',')
        except ValueError:
            print("Invalid syntax")
            continue
        param: str = a
        try:
            x = float(a)
            param = b
            y = float(b)
            param = c
            z = float(c)
            valid = True
        except ValueError as e:
            print(f"Error on parameter '{param}': {e}")
    return (x, y, z)


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    cordinates = get_player_pos()
    print(f"Got a first tuple: {cordinates}")
    print(f"It includes: X={cordinates[0]}, Y={cordinates[1]}, "
          f"Z={cordinates[2]}")
    dist_center = math.sqrt(cordinates[0] ** 2 + cordinates[1] ** 2
                            + cordinates[2] ** 2)
    print(f"Distance to center: {round(dist_center, 4)}")
    print("Get a second set of coordinates")
    cordinates2 = get_player_pos()
    dist_center = math.sqrt((cordinates2[0] - cordinates[0]) ** 2 +
                            (cordinates2[1] - cordinates[1]) ** 2
                            + (cordinates2[2] - cordinates[2]) ** 2)
    print(f"Distance between the 2 sets of coordinates:"
          f" {round(dist_center, 4)}")
