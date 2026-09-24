# Write a python program to print all perfect numbers between given interval using functions.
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

def print_perfect_in_interval(start: int, end: int) -> None:
    i = start
    while i <= end:
        if is_perfect(i):
            print(i)
        i += 1

def main() -> None:
    start = int(input("Enter start of interval : "))
    end   = int(input("Enter end of interval   : "))
    if start > end:
        print("Start must be less than or equal to end")
        return
    print(f"Perfect numbers between {start} and {end} :")
    print_perfect_in_interval(start, end)

if __name__ == "__main__":
    main()
