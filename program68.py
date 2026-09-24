# Write a python program to find reverse of a string.
def reverse_string(s: str) -> str:
    reversed_s = ''
    i = len(s) - 1
    while i >= 0:
        reversed_s += s[i]
        i -= 1
    return reversed_s

def main() -> None:
    s = input("Enter a string : ")
    print(f"Reversed string : {reverse_string(s)}")

if __name__ == "__main__":
    main()
