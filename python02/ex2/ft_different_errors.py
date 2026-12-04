def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    if operation_number == 1:
        int(40/0)
    if operation_number == 2:
        file = open("/non/existent/file")
        print(file)
    if operation_number == 3:
        a: str = "hello" + 2
        print(a)
    else:
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    data = 0
    while data <= 4:
        try:
            print(f"Testing operation {data}...")
            garden_operations(data)
            print("Operation completed successfully\n")
            data += 1
        except ValueError as error:
            print(f"Caught ValueError: {error}")
            data += 1
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
            data += 1
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}")
            data += 1
        except TypeError as error:
            print(f"Caught TypeError: {error}")
            data += 1
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
