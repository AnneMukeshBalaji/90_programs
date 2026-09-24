# Write a python program to find first occurrence of a character in a given string.
def first_occurrence(s: str, ch: str) -> int:
    i = 0
    while i < len(s):
        if s[i] == ch:
            return i
        i += 1
    return -1

def main() -> None:
    s  = input("Enter a string    : ")
    ch = input("Enter a character : ")
    if len(ch) != 1:
        print("Enter only a single character")
        return
    index = first_occurrence(s, ch)
    if index == -1:
        print(f"'{ch}' not found in '{s}'")
    else:
        print(f"First occurrence of '{ch}' is at index {index}")

if __name__ == "__main__":
    main()
