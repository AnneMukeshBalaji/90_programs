# Write a python program to print the Alternate Elements in an Array.
def print_alternate_elements(arr: list) -> None:
    i = 0
    while i < len(arr):
        print(arr[i])
        i += 2

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    print("Alternate elements :")
    print_alternate_elements(arr)

if __name__ == "__main__":
    main()
