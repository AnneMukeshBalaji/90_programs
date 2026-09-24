# Write a python program to count occurrences of a character in given string.
def count_occurrences(s: str, ch: str) -> int:
    count = 0
    i = 0
    while i < len(s):
        if s[i] == ch:
            count += 1
        i += 1
    return count

def main() -> None:
    s  = input("Enter a string    : ")
    ch = input("Enter a character : ")
    if len(ch) != 1:
        print("Enter only a single character")
        return
    print(f"'{ch}' occurs {count_occurrences(s, ch)} time(s) in '{s}'")

if __name__ == "__main__":
    main()
