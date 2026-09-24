# Write a python program to print reverse case of a given string.
def reverse_case(s: str) -> str:
    result = ''
    i = 0
    while i < len(s):
        if s[i].isupper():
            result += s[i].lower()
        elif s[i].islower():
            result += s[i].upper()
        else:
            result += s[i]
        i += 1
    return result

def main() -> None:
    s = input("Enter a string : ")
    print(f"Reverse case : {reverse_case(s)}")

if __name__ == "__main__":
    main()
