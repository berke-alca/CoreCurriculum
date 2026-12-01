def garden_operations(operation_number) -> None:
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


def test_error_types():
    print("=== Garden Error Types Demo ===\n")
    data = 0
    while data <= 4:
        try:
            print(f"Testing operation {data}...")
            garden_operations(data)
            print("Operation completed successfully\n")
            data += 1
        except ValueError as error:
            print(f"Caught ValueError: {error}\n")
            data += 1
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}\n")
            data += 1
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}\n")
            data += 1
        except TypeError as error:
            print(f"Caught TypeErorr: {error}\n")
            data += 1
        except ValueError as error:
            print(f"{error}\n")
            data += 1
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
