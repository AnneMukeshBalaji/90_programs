# Write a python program to print all Armstrong numbers between 1 to n.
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

def print_armstrong_numbers(n: int) -> None:
    i = 1
    while i <= n:
        if is_armstrong(i):
            print(i)
        i += 1

def main() -> None:
    n = int(input("Enter a Number : "))
    if n <= 0:
        print("Enter a positive number")
        return
    print(f"Armstrong numbers between 1 to {n} :")
    print_armstrong_numbers(n)

if __name__ == "__main__":
    main()
