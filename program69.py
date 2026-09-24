# Write a python program to check whether a string is palindrome or not.
def is_palindrome(s: str) -> bool:
    first  = 0
    last   = len(s) - 1
    while first < last:
        if s[first] != s[last]:
            return False
        first += 1
        last  -= 1
    return True

def main() -> None:
    s = input("Enter a string : ")
    if is_palindrome(s):
        print(f"'{s}' is a Palindrome")
    else:
        print(f"'{s}' is NOT a Palindrome")

if __name__ == "__main__":
    main()
