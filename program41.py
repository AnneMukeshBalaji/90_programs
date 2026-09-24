# Write a python program to find sum of all prime numbers between 1 to n.
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def sum_of_primes(n: int) -> int:
    total = 0
    i = 2
    while i <= n:
        if is_prime(i):
            total += i
        i += 1
    return total

def main() -> None:
    n = int(input("Enter a Number : "))
    if n < 2:
        print("No prime numbers in this range")
        return
    print(f"Sum of prime numbers between 1 to {n} : {sum_of_primes(n)}")

if __name__ == "__main__":
    main()
