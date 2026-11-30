def counting_sort(arr):
    count = [0] * (max(arr) + 1)

    for num in arr:
        count[num] += 1

    result = []

    for i in range(len(count)):
        for j in range(count[i]):
            result.append(i)

    return result


number = [6, 12, 2, 70, 26, 13, 21, 0, 34, 19]

print("sorted array:", counting_sort(number))