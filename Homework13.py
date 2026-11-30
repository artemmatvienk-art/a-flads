def count_occurrences(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        mid = (left + right) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    first = left

    left = 0
    right = len(arr)

    while left < right:
        mid = (left + right) // 2
        if number[mid] <= target:
            left = mid + 1
        else:
            right = mid

    last = left

    return last - first


number = [7, 12, 7, 70, 26, 13, 21, 0, 34, 7]
target = 7

print("times in array:", count_occurrences(number, target))