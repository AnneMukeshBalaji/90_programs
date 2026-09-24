# Write a python program to count frequency of each element in an array.
def count_frequency(arr: list) -> None:
    visited = []
    i = 0
    while i < len(arr):
        if arr[i] not in visited:
            count = 0
            j = 0
            while j < len(arr):
                if arr[j] == arr[i]:
                    count += 1
                j += 1
            print(f"{arr[i]} appears {count} time(s)")
            visited.append(arr[i])
        i += 1

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    count_frequency(arr)

if __name__ == "__main__":
    main()
