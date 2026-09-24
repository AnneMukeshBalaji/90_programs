# Write a python program to read file contents and display on console.
def read_file(filename: str) -> None:
    file = open(filename, 'r')
    content = file.read()
    file.close()
    print(content)

def main() -> None:
    filename = input("Enter file name : ")
    try:
        read_file(filename)
    except FileNotFoundError:
        print(f"File '{filename}' not found")

if __name__ == "__main__":
    main()
