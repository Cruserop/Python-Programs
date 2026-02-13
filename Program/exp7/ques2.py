def sum_of_cubes(n):
    total = 0
    for i in range(1, n):
        total += i ** 3
    return total


num = 5
print(f"Sum of cubes smaller than {num}:", sum_of_cubes(num))