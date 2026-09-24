# Write a python program to find lowest frequency character in a string.
def lowest_frequency_char(s: str) -> str:
    min_count = len(s) + 1
    min_char  = ''
    i = 0
    while i < len(s):
        count = 0
        j = 0
        while j < len(s):
            if s[j] == s[i]:
                count += 1
            j += 1
        if count < min_count:
            min_count = count
            min_char  = s[i]
        i += 1
    return min_char

def main() -> None:
    s = input("Enter a string : ")
    if len(s) == 0:
        print("Enter a non-empty string")
        return
    ch = lowest_frequency_char(s)
    print(f"Lowest frequency character : '{ch}'")

if __name__ == "__main__":
    main()
