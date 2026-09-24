# Write a python program to calculate product of digits of a number.
def product_of_numbers(n:int) -> int :
    if n < 0 :
         n = -n
    product = 1 
    while(n > 0):
        digit = n % 10 
        product *= digit 
        n = n // 10
    return product
def main() -> None:
    n = int(input("Enter a Number : "))
    print(f'product of digits of {n} is : {product_of_numbers(n)}')
if __name__ == "__main__":
        main()

