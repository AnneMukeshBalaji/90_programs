# Write a python program to calculate factorial of a number.
def factorial(n: int) -> int:
    result = 1
    i = 2
    while i <= n:
        result *= i
        i += 1
    return result

def main() -> None:
    n = int(input("Enter a Number : "))
    if n < 0:
        print("Factorial is not defined for negative numbers")
        return
    print(f"Factorial of {n} is : {factorial(n)}")

if __name__ == "__main__":
    main()
