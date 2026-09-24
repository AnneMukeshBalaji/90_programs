# Write a python program to merge two file to third file.
def merge_files(file1: str, file2: str, output_file: str) -> None:
    f_out = open(output_file, 'w')
    f1 = open(file1, 'r')
    f_out.write(f1.read())
    f1.close()
    f2 = open(file2, 'r')
    f_out.write(f2.read())
    f2.close()
    f_out.close()
    print(f"'{file1}' and '{file2}' merged into '{output_file}' successfully")

def main() -> None:
    file1       = input("Enter first file name  : ")
    file2       = input("Enter second file name : ")
    output_file = input("Enter output file name : ")
    try:
        merge_files(file1, file2, output_file)
    except FileNotFoundError as e:
        print(f"File not found : {e}")

if __name__ == "__main__":
    main()
