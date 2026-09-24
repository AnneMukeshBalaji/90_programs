# Write a python program to print all Perfect numbers between 1 to n.
def is_perfect(n: int) -> bool:
    if n <= 1:
        return False
    total = 0
    i = 1
    while i < n:
        if n % i == 0:
            total += i
        i += 1
    return total == n

def print_perfect_numbers(n: int) -> None:
    i = 1
    while i <= n:
        if is_perfect(i):
            print(i)
        i += 1

def main() -> None:
    n = int(input("Enter a Number : "))
    if n <= 0:
        print("Enter a positive number")
        return
    print(f"Perfect numbers between 1 to {n} :")
    print_perfect_numbers(n)

if __name__ == "__main__":
    main()
