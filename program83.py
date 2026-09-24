# Write a python program to check whether a number is prime, Armstrong or perfect number using functions.
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def count_digits(n: int) -> int:
    count = 0
    while n > 0:
        count += 1
        n = n // 10
    return count

def is_armstrong(n: int) -> bool:
    power  = count_digits(n)
    total  = 0
    temp   = n
    while temp > 0:
        digit  = temp % 10
        result = 1
        i = 0
        while i < power:
            result *= digit
            i += 1
        total += result
        temp  = temp // 10
    return total == n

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
    if is_prime(n):
        print(f"{n} is a Prime number")
    else:
        print(f"{n} is NOT a Prime number")
    if is_armstrong(n):
        print(f"{n} is an Armstrong number")
    else:
        print(f"{n} is NOT an Armstrong number")
    if is_perfect(n):
        print(f"{n} is a Perfect number")
    else:
        print(f"{n} is NOT a Perfect number")

if __name__ == "__main__":
    main()
