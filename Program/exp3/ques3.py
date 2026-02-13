num1 = int(input("Enter the fist value to check\n"))
num2 = int(input("Enter the second value to check\n"))
if num1 > num2:
    print(f"{num1} is the greatest.")
elif num2 > num1:
    print(f"{num2} is the greatest.")
else:
    print("Both numbers are equal.")
