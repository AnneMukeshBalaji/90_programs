# Write a python program to count characters, words and lines in a text file.
def count_file_stats(filename: str) -> None:
    f = open(filename, 'r')
    content    = f.read()
    f.close()
    char_count = len(content)
    line_count = content.count('\n') + (1 if content and content[-1] != '\n' else 0)
    word_count = 0
    in_word    = False
    i = 0
    while i < len(content):
        if content[i] not in (' ', '\n', '\t') and not in_word:
            in_word    = True
            word_count += 1
        elif content[i] in (' ', '\n', '\t'):
            in_word = False
        i += 1
    print(f"Characters : {char_count}")
    print(f"Words      : {word_count}")
    print(f"Lines      : {line_count}")

def main() -> None:
    filename = input("Enter file name : ")
    try:
        count_file_stats(filename)
    except FileNotFoundError:
        print(f"File '{filename}' not found")

if __name__ == "__main__":
    main()
