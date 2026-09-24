# Write a python program to read numbers from a file and write even, odd and prime numbers to separate file.
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def int_to_str(n: int) -> str:
    if n == 0:
        return '0'
    negative = n < 0
    if negative:
        n = -n
    result = ''
    while n > 0:
        result = chr((n % 10) + ord('0')) + result
        n = n // 10
    if negative:
        result = '-' + result
    return result

def separate_numbers(input_file: str, even_file: str, odd_file: str, prime_file: str) -> None:
    f_in    = open(input_file, 'r')
    f_even  = open(even_file,  'w')
    f_odd   = open(odd_file,   'w')
    f_prime = open(prime_file, 'w')
    line = f_in.readline()
    while line:
        line = line.strip()
        if line != '':
            n = int(line)
            if n % 2 == 0:
                f_even.write(int_to_str(n) + '\n')
            else:
                f_odd.write(int_to_str(n) + '\n')
            if is_prime(n):
                f_prime.write(int_to_str(n) + '\n')
        line = f_in.readline()
    f_in.close()
    f_even.close()
    f_odd.close()
    f_prime.close()
    print("Numbers separated and written to files successfully")

def main() -> None:
    input_file = input("Enter input file name  : ")
    even_file  = input("Enter even file name   : ")
    odd_file   = input("Enter odd file name    : ")
    prime_file = input("Enter prime file name  : ")
    try:
        separate_numbers(input_file, even_file, odd_file, prime_file)
    except FileNotFoundError:
        print(f"File '{input_file}' not found")

if __name__ == "__main__":
    main()
