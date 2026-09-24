# Write a python program to create a file and write contents, save and close the file.
def create_and_write_file(filename: str, content: str) -> None:
    file = open(filename, 'w')
    file.write(content)
    file.close()
    print(f"File '{filename}' created and saved successfully")

def main() -> None:
    filename = input("Enter file name : ")
    print("Enter content (type 'END' on a new line to stop) :")
    content = ''
    while True:
        line = input()
        if line == 'END':
            break
        if content != '':
            content += '\n'
        content += line
    create_and_write_file(filename, content)

if __name__ == "__main__":
    main()
