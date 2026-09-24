# Write a python program to count total number of vowels and consonants in a string.
def count_vowels_consonants(s: str) -> None:
    vowels     = 'aeiouAEIOU'
    vowel_count     = 0
    consonant_count = 0
    i = 0
    while i < len(s):
        if s[i].isalpha():
            if s[i] in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
        i += 1
    print(f"Total vowels     : {vowel_count}")
    print(f"Total consonants : {consonant_count}")

def main() -> None:
    s = input("Enter a string : ")
    count_vowels_consonants(s)

if __name__ == "__main__":
    main()
