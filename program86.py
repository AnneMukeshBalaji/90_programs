# Write a python program to print all Armstrong numbers between given interval using functions.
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

def print_armstrong_in_interval(start: int, end: int) -> None:
    i = start
    while i <= end:
        if is_armstrong(i):
            print(i)
        i += 1

def main() -> None:
    start = int(input("Enter start of interval : "))
    end   = int(input("Enter end of interval   : "))
    if start > end:
        print("Start must be less than or equal to end")
        return
    print(f"Armstrong numbers between {start} and {end} :")
    print_armstrong_in_interval(start, end)

if __name__ == "__main__":
    main()
