# Write a python program to print all negative elements in an array.
def print_negative_elements(arr: list) -> None:
    i = 0
    while i < len(arr):
        if arr[i] < 0:
            print(arr[i])
        i += 1

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        element = int(input(f"Enter element {i + 1} : "))
        arr.append(element)
        i += 1
    print("Negative elements in the array :")
    print_negative_elements(arr)

if __name__ == "__main__":
    main()
