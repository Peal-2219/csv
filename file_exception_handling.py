# file_exception_handling.py

def write_file(filename, content):
    try:
        with open(filename, 'w') as file:
            file.write(content)
        print("Data written successfully.")

    except PermissionError:
        print("Error: You don't have permission to write to this file.")
    except IOError:
        print("Error: Problem occurred while writing to the file.")
    except Exception as e:
        print("Unexpected error:", e)


def read_file(filename):
    try:
        with open(filename, 'r') as file:
            data = file.read()
        print("File Content:\n", data)

    except FileNotFoundError:
        print("Error: File does not exist.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    except IOError:
        print("Error: Problem occurred while reading the file.")
    except Exception as e:
        print("Unexpected error:", e)


def append_file(filename, content):
    try:
        with open(filename, 'a') as file:
            file.write(content)
        print("Data appended successfully.")

    except PermissionError:
        print("Error: You don't have permission to append to this file.")
    except IOError:
        print("Error: Problem occurred while appending to the file.")
    except Exception as e:
        print("Unexpected error:", e)


# Main Program
if __name__ == "__main__":
    filename = "sample.txt"

    write_file(filename, "Hello, this is first line.\n")
    append_file(filename, "This is appended line.\n")
    read_file(filename)