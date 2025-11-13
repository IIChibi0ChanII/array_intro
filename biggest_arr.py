def biggest_arr(arr, size_arr):
    max_ = arr[0]
    for i in range(size_arr):
        if arr[i] > max_:
            max_ = arr[i]
    return max_

def smallest_arr(arr, size_arr):
    min_ = arr[0]
    for i in range(size_arr):
        if arr[i] < min_:
            min_ = arr[i]
    return min_

arr = [1,4,5,2,5,8,5,2,6,8]
size_arr = len(arr)
print(biggest_arr(arr, size_arr))
print(smallest_arr(arr, size_arr))