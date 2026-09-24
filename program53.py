# Write a python program to count total number of even and odd elements in an array.
def count_even_odd(arr: list) -> tuple:
    even_count = 0
    odd_count  = 0
    i = 0
    while i < len(arr):
        if arr[i] % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
        i += 1
    return even_count, odd_count

def main() -> None:
    n = int(input("Enter number of elements : "))
    arr = []
    i = 0
    while i < n:
        arr.append(int(input(f"Enter element {i + 1} : ")))
        i += 1
    even_count, odd_count = count_even_odd(arr)
    print(f"Total even elements : {even_count}")
    print(f"Total odd elements  : {odd_count}")

if __name__ == "__main__":
    main()
