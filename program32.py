# Write a python program to enter a number and print its reverse.
def reverse_number(n: int) -> int:
    negative = n < 0
    if negative:
        n = -n
    reversed_n = 0
    while n > 0:
        digit = n % 10
        reversed_n = reversed_n * 10 + digit
        n = n // 10
    return -reversed_n if negative else reversed_n

def main() -> None:
    n = int(input("Enter a Number : "))
    print(f"Reverse of {n} is : {reverse_number(n)}")

if __name__ == "__main__":
    main()
