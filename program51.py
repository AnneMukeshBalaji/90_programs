# Write a python program to find second largest element in an array.
def second_largest(arr: list) -> int:
    first  = arr[0]
    second = arr[0]
    i = 1
    while i < len(arr):
        if arr[i] > first:
            second = first
            first  = arr[i]
        elif arr[i] > second and arr[i] != first:
            second = arr[i]
        i += 1
    return second

def main() -> None:
    n = int(input("Enter number of elements : "))
    if n < 2:
        print("Enter at least 2 elements")
        return
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    print(f"Second largest element : {second_largest(arr)}")

if __name__ == "__main__":
    main()
