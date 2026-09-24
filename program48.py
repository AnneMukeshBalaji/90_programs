# Write a python program to print all Strong numbers between 1 to n.
def factorial(n: int) -> int:
    result = 1
    i = 2
    while i <= n:
        result *= i
        i += 1
    return result

def is_strong(n: int) -> bool:
    total = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        total += factorial(digit)
        temp = temp // 10
    return total == n

def print_strong_numbers(n: int) -> None:
    i = 1
    while i <= n:
        if is_strong(i):
            print(i)
        i += 1

def main() -> None:
    n = int(input("Enter a Number : "))
    if n <= 0:
        print("Enter a positive number")
        return
    print(f"Strong numbers between 1 to {n} :")
    print_strong_numbers(n)

if __name__ == "__main__":
    main()
