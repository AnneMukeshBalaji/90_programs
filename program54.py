# Write a python program to count total number of negative elements in an array.
def count_negative(arr: list) -> int:
    count = 0
    i = 0
    while i < len(arr):
        if arr[i] < 0:
            count += 1
        i += 1
    return count

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    print(f"Total negative elements : {count_negative(arr)}")

if __name__ == "__main__":
    main()
