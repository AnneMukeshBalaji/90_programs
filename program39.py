# Write a python program to check whether a number is Prime number or not.
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def main() -> None:
    n = int(input("Enter a Number : "))
    if is_prime(n):
        print(f"{n} is a Prime number")
    else:
        print(f"{n} is NOT a Prime number")

if __name__ == "__main__":
    main()
