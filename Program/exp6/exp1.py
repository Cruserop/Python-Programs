n = int(input("Enter the number of values: "))
values = []

for _ in range(n):
    value = int(input("Enter a value (0-3): "))
    values.append(value)

count = [0] * 4  # List of 4 zeros for counts of values 0, 1, 2, 3

for value in values:
    count[value] += 1

for i in range(4):
    print(f"Value {i} occurred {count[i]}times")