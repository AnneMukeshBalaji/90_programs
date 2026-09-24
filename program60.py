# Write a python program to delete an element from an array at specified position.
def delete_element(arr: list, pos: int) -> list:
    i = pos
    while i < len(arr) - 1:
        arr[i] = arr[i + 1]
        i += 1
    arr.pop()
    return arr

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    pos = int(input(f"Enter position to delete (1 to {n}) : ")) - 1
    if pos < 0 or pos >= n:
        print("Invalid position")
        return
    delete_element(arr, pos)
    print(f"Array after deletion : {arr}")

if __name__ == "__main__":
    main()
