# Write a python program to enter a number and print it in words.
def number_to_words(n: int) -> str:
    words = ["Zero","One","Two","Three","Four","Five","Six","Seven","Eight","Nine"]
    if n < 0:
        return "Negative " + number_to_words(-n)
    if n == 0:
        return "Zero"
    digits = []
    temp = n
    while temp > 0:
        digits.append(temp % 10)
        temp = temp // 10
    left  = 0
    right = len(digits) - 1
    while left < right:
        digits[left], digits[right] = digits[right], digits[left]
        left  += 1
        right -= 1
    result = ''
    i = 0
    while i < len(digits):
        if i > 0:
            result += ' '
        result += words[digits[i]]
        i += 1
    return result

def main() -> None:
    n = int(input("Enter a Number : "))
    print(number_to_words(n))

if __name__ == "__main__":
    main()
