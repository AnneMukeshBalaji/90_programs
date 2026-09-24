# Write a python program to print all Prime numbers between 1 to n.
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def print_primes(n: int) -> None:
    i = 2
    while i <= n:
        if is_prime(i):
            print(i)
        i += 1

def main() -> None:
    n = int(input("Enter a Number : "))
    if n < 2:
        print("No prime numbers in this range")
        return
    print(f"Prime numbers between 1 to {n} :")
    print_primes(n)

if __name__ == "__main__":
    main()
