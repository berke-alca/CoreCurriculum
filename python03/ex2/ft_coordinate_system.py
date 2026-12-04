def get_player_pos() -> tuple[float, float, float]:
    valid: bool = False
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    while not valid:
        text = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            a, b, c = text.split(',')
            x = float(a)
            y = float(b)
            z = float(c)
            valid = True
        except ValueError:
            print("Invalid syntax")
    return (x, y, z)


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    cordinates = get_player_pos
    print(cordinates)
