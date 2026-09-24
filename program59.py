# Write a python program to count total number of duplicate elements in an array.
def count_duplicates(arr: list) -> int:
    count = 0
    visited = []
    i = 0
    while i < len(arr):
        if arr[i] not in visited:
            j = i + 1
            while j < len(arr):
                if arr[j] == arr[i]:
                    count += 1
                    break
                j += 1
            visited.append(arr[i])
        i += 1
    return count

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    print(f"Total duplicate elements : {count_duplicates(arr)}")

if __name__ == "__main__":
    main()
