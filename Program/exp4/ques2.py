n = int(input("Enter the number: "))
power = len(str(n))
sum = sum(int(digit) ** power for digit in str(n))
if sum == n:
    print(f"{n} is an Armstrong number.")
else:
    print(f"{n} is not an Armstrong number.")