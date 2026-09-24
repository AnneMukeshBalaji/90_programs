# Write a python program to find frequency of each digit in a given integer.
def digit_frequency(n: int) -> None:
    if n < 0:
        n = -n
    freq = [0] * 10
    if n == 0:
        freq[0] = 1
    while n > 0:
        digit = n % 10
        freq[digit] += 1
        n = n // 10
    for i in range(10):
        if freq[i] > 0:
            print(f"Digit {i} appears {freq[i]} time(s)")

def main() -> None:
    n = int(input("Enter a Number : "))
    digit_frequency(n)

if __name__ == "__main__":
    main()
