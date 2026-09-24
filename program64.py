# Write a python program to find length of a string and compare and concatenate two strings.
def string_operations(s1: str, s2: str) -> None:
    print(f"Length of '{s1}' : {len(s1)}")
    print(f"Length of '{s2}' : {len(s2)}")
    if s1 == s2:
        print("Both strings are equal")
    else:
        print("Both strings are not equal")
    print(f"Concatenated string : {s1 + s2}")

def main() -> None:
    s1 = input("Enter first string  : ")
    s2 = input("Enter second string : ")
    string_operations(s1, s2)

if __name__ == "__main__":
    main()
