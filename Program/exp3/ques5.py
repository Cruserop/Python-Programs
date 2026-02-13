x = float(input("Enter coefficient x: "))
y = float(input("Enter coefficient y: "))
z = float(input("Enter coefficient z: "))
dis= y**2 - 4*x*z
if dis > 0:
        root = "Real and Distinct"
elif dis == 0:
        root = "Real and Identical"
else:
        root = "Imaginary"
print(f"Nature of Roots: {root}")