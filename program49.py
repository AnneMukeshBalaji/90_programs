# Write a python program to print Fibonacci series up to n terms.
def print_fibonacci(n: int) -> None:
    a = 0
    b = 1
    i = 1
    while i <= n:
        print(a)
        temp = a + b
        a = b
        b = temp
        i += 1

def main() -> None:
    n = int(input("Enter number of terms : "))
    if n <= 0:
        print("Enter a positive number")
        return
    print(f"Fibonacci series up to {n} terms :")
    print_fibonacci(n)

if __name__ == "__main__":
    main()
