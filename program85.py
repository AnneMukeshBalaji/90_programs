# Write a python program to print all strong numbers between given interval using functions.
def factorial(n: int) -> int:
    result = 1
    i = 2
    while i <= n:
        result *= i
        i += 1
    return result

def is_strong(n: int) -> bool:
    total = 0
    temp  = n
    while temp > 0:
        digit = temp % 10
        total += factorial(digit)
        temp  = temp // 10
    return total == n

def print_strong_in_interval(start: int, end: int) -> None:
    i = start
    while i <= end:
        if is_strong(i):
            print(i)
        i += 1

def main() -> None:
    start = int(input("Enter start of interval : "))
    end   = int(input("Enter end of interval   : "))
    if start > end:
        print("Start must be less than or equal to end")
        return
    print(f"Strong numbers between {start} and {end} :")
    print_strong_in_interval(start, end)

if __name__ == "__main__":
    main()
