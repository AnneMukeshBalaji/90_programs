# Write a python program to copy all elements from an array to another array.
def copy_array(arr: list) -> list:
    copied = []
    i = 0
    while i < len(arr):
        copied.append(arr[i])
        i += 1
    return copied

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    copied = copy_array(arr)
    print(f"Original array : {arr}")
    print(f"Copied array   : {copied}")

if __name__ == "__main__":
    main()
