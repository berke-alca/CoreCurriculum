def input_temperature(temp_str: None) -> int:
    value1: int = int(temp_str)
    if value1 > 40 or value1 < 0:
        raise ValueError(f"{value1}°C is too hot for plants (max 40°C)")
    if value1 < 0:
        raise ValueError(f"{value1}°C is too cold for plants (min 0°C)")
    return value1


def test_temperature() -> int:
    print("=== Garden Temperature Checker ===\n")
    data = "25"
    print(f"Input data is '{data}'")
    try:
        value = input_temperature(data)
        print(f"Temperature is now {value}°C\n")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")
    data = "abc"
    print(f"Input data is '{data}'")
    try:
        value = input_temperature(data)
        print(f"Temperature is now {value}°C\n")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")
    data = "100"
    print(f"Input data is '{data}'")
    try:
        value = input_temperature(data)
        print(f"Temperature is now {value}°C\n")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")
    data = "-50"
    print(f"Input data is '{data}'")
    try:
        value = input_temperature(data)
        print(f"Temperature is now {value}°C\n")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")
    print("All tests completed - program didn't crash!")
    return value


if __name__ == "__main__":
    test_temperature()
