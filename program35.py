# Write a python program to print all ASCII character with their values.
def print_ascii_characters() -> None:
    i = 0
    while i <= 127:
        print(f"{i} -> {chr(i)}")
        i += 1

def main() -> None:
    print_ascii_characters()

if __name__ == "__main__":
    main()
