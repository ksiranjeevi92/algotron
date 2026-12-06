lst = [12, 45, 67, 8, 9]


def find_second_largest(lst):
    if len(lst) < 2:
        return None
    largest = 0
    second_largest = 0

    for num in lst:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num
    return second_largest


print(find_second_largest(lst))