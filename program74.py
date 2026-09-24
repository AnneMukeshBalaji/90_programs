# Write a python program to find highest frequency character in a string.
def highest_frequency_char(s: str) -> str:
    max_count = 0
    max_char  = ''
    i = 0
    while i < len(s):
        count = 0
        j = 0
        while j < len(s):
            if s[j] == s[i]:
                count += 1
            j += 1
        if count > max_count:
            max_count = count
            max_char  = s[i]
        i += 1
    return max_char

def main() -> None:
    s = input("Enter a string : ")
    if len(s) == 0:
        print("Enter a non-empty string")
        return
    ch = highest_frequency_char(s)
    print(f"Highest frequency character : '{ch}'")

if __name__ == "__main__":
    main()
