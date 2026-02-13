sequence = (10, 23, 43, 43)
number = int(input("enter the number to check"))

if number in sequence:
    print(f"{number} is in the sequence.")
else:
    print(f"{number} is not in the sequence")