def input_temperature(temp_str) -> int:
    return int(temp_str)


def test_temperature() -> int:
    print("=== Garden Temperature ===\n")
    data = "25"
    print(f"Input data is '{data}'")
    try:
        value = input_temperature(data)
        print(f"Temperature is now {value}°C\n")
        return value
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    data = "abc"
    print(f"Input data is '{data}'")
    try:
        value = input_temperature(data)
        print(f"Temperature is now {value}°C\n")
        return value
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")
    print("All tests completed - program didn't crash!\n")


test_temperature()
