string = "Hello, world!"


char = input("Enter a character to check: ")


if char in string:
    print(f"'{char}' is in the string.")
else:
    print(f"'{char}' is not in the string.")