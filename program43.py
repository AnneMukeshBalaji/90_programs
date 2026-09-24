# Write a python program to check whether a number is Armstrong number or not.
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

def main() -> None:
    n = int(input("Enter a Number : "))
    if n < 0:
        print("Enter a non-negative number")
        return
    if is_armstrong(n):
        print(f"{n} is an Armstrong number")
    else:
        print(f"{n} is NOT an Armstrong number")

if __name__ == "__main__":
    main()
