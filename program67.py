# Write a python program to count total number of words in a string.
def count_words(s: str) -> int:
    count = 0
    in_word = False
    i = 0
    while i < len(s):
        if s[i] != ' ' and not in_word:
            in_word = True
            count += 1
        elif s[i] == ' ':
            in_word = False
        i += 1
    return count

def main() -> None:
    s = input("Enter a string : ")
    print(f"Total number of words : {count_words(s)}")

if __name__ == "__main__":
    main()
