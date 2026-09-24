# Write a python program to search all occurrences of a character in given string.
def all_occurrences(s: str, ch: str) -> list:
    indices = []
    i = 0
    while i < len(s):
        if s[i] == ch:
            indices.append(i)
        i += 1
    return indices

def main() -> None:
    s  = input("Enter a string    : ")
    ch = input("Enter a character : ")
    if len(ch) != 1:
        print("Enter only a single character")
        return
    indices = all_occurrences(s, ch)
    if not indices:
        print(f"'{ch}' not found in '{s}'")
    else:
        print(f"'{ch}' found at indices : {indices}")

if __name__ == "__main__":
    main()
