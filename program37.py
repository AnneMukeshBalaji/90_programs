# Write a python program to find all factors of a number.
def find_factors(n: int) -> list:
    factors = []
    i = 1
    while i <= n:
        if n % i == 0:
            factors.append(i)
        i += 1
    return factors

def main() -> None:
    n = int(input("Enter a Number : "))
    if n <= 0:
        print("Enter a positive number")
        return
    print(f"Factors of {n} : {find_factors(n)}")

if __name__ == "__main__":
    main()
