def find_max_min(numbers):
    max_num = numbers[0]
    min_num = numbers[0]

    for num in numbers[1:]:
        if num > max_num:
            max_num = num
        if num < min_num:
            min_num = num

    return max_num, min_num


nums = [10, 6, 8, 90, 12, 56]
print("Max and Min:", find_max_min(nums))  