# Write a python program to find power of a number using for loop.
def power(base: int, exp: int) -> int:
    result = 1
    for _ in range(exp):
        result *= base
    return result

def main() -> None:
    base = int(input("Enter base : "))
    exp  = int(input("Enter exponent : "))
    if exp < 0:
        print("Exponent must be non-negative")
        return
    print(f"{base} ^ {exp} = {power(base, exp)}")

if __name__ == "__main__":
    main()
