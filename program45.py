# Write a python program to check whether a number is Perfect number or not.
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

def main() -> None:
    n = int(input("Enter a Number : "))
    if n <= 0:
        print("Enter a positive number")
        return
    if is_perfect(n):
        print(f"{n} is a Perfect number")
    else:
        print(f"{n} is NOT a Perfect number")

if __name__ == "__main__":
    main()
