# Write a python program to copy contents from one file to another file.
def copy_file(source: str, destination: str) -> None:
    f_source = open(source, 'r')
    content  = f_source.read()
    f_source.close()
    f_dest = open(destination, 'w')
    f_dest.write(content)
    f_dest.close()
    print(f"Contents copied from '{source}' to '{destination}' successfully")

def main() -> None:
    source      = input("Enter source file name      : ")
    destination = input("Enter destination file name : ")
    try:
        copy_file(source, destination)
    except FileNotFoundError:
        print(f"File '{source}' not found")

if __name__ == "__main__":
    main()
