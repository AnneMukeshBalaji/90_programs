# Write a python program to find total number of alphabets, digits or special character in a string.
def count_chars(s: str) -> None:
    alpha_count   = 0
    digit_count   = 0
    special_count = 0
    i = 0
    while i < len(s):
        if s[i].isalpha():
            alpha_count += 1
        elif s[i].isdigit():
            digit_count += 1
        else:
            special_count += 1
        i += 1
    print(f"Alphabets       : {alpha_count}")
    print(f"Digits          : {digit_count}")
    print(f"Special chars   : {special_count}")

def main() -> None:
    s = input("Enter a string : ")
    count_chars(s)

if __name__ == "__main__":
    main()
