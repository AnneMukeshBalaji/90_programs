# Write a python program to print all unique elements in the array.
def print_unique_elements(arr: list) -> None:
    i = 0
    while i < len(arr):
        count = 0
        j = 0
        while j < len(arr):
            if arr[i] == arr[j]:
                count += 1
            j += 1
        if count == 1:
            print(arr[i])
        i += 1

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    print("Unique elements in the array :")
    print_unique_elements(arr)

if __name__ == "__main__":
    main()
