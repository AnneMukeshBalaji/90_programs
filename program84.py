# Write a python program to find all prime numbers between given interval using functions.
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def print_primes_in_interval(start: int, end: int) -> None:
    i = start
    while i <= end:
        if is_prime(i):
            print(i)
        i += 1

def main() -> None:
    start = int(input("Enter start of interval : "))
    end   = int(input("Enter end of interval   : "))
    if start > end:
        print("Start must be less than or equal to end")
        return
    print(f"Prime numbers between {start} and {end} :")
    print_primes_in_interval(start, end)

if __name__ == "__main__":
    main()
