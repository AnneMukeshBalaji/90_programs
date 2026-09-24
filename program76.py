# Write a python program to count frequency of each character in a string.
def count_char_frequency(s: str) -> None:
    visited = []
    i = 0
    while i < len(s):
        if s[i] not in visited:
            count = 0
            j = 0
            while j < len(s):
                if s[j] == s[i]:
                    count += 1
                j += 1
            print(f"'{s[i]}' appears {count} time(s)")
            visited.append(s[i])
        i += 1

def main() -> None:
    s = input("Enter a string : ")
    if len(s) == 0:
        print("Enter a non-empty string")
        return
    count_char_frequency(s)

if __name__ == "__main__":
    main()
