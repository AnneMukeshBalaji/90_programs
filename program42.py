# Write a python program to find all prime factors of a number.
def prime_factors(n: int) -> list:
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n = n // d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def main() -> None:
    n = int(input("Enter a Number : "))
    if n <= 1:
        print("Enter a number greater than 1")
        return
    print(f"Prime factors of {n} : {prime_factors(n)}")

if __name__ == "__main__":
    main()
