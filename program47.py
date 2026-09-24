# Write a python program to check whether a number is Strong number or not.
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

def main() -> None:
    n = int(input("Enter a Number : "))
    if n <= 0:
        print("Enter a positive number")
        return
    if is_strong(n):
        print(f"{n} is a Strong number")
    else:
        print(f"{n} is NOT a Strong number")

if __name__ == "__main__":
    main()
