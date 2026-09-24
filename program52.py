# Write a python program to find maximum and minimum element in an array.
def find_max_min(arr: list) -> tuple:
    max_val = arr[0]
    min_val = arr[0]
    i = 1
    while i < len(arr):
        if arr[i] > max_val:
            max_val = arr[i]
        if arr[i] < min_val:
            min_val = arr[i]
        i += 1
    return max_val, min_val

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    max_val, min_val = find_max_min(arr)
    print(f"Maximum element : {max_val}")
    print(f"Minimum element : {min_val}")

if __name__ == "__main__":
    main()
