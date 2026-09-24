# Write a python program to find last occurrence of a character in a given string.
def last_occurrence(s: str, ch: str) -> int:
    index = -1
    i = 0
    while i < len(s):
        if s[i] == ch:
            index = i
        i += 1
    return index

def main() -> None:
    s  = input("Enter a string    : ")
    ch = input("Enter a character : ")
    if len(ch) != 1:
        print("Enter only a single character")
        return
    index = last_occurrence(s, ch)
    if index == -1:
        print(f"'{ch}' not found in '{s}'")
    else:
        print(f"Last occurrence of '{ch}' is at index {index}")

if __name__ == "__main__":
    main()
