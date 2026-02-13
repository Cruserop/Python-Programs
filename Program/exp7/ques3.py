def print_numbers(n, current=1):
    if current > n:
        return
    print(current, end=' ')
    print_numbers(n, current + 1)


print("\nPrint 1 to n using recursion:")
print_numbers(5)  
