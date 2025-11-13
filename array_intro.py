def array_mean(arr, size_arr):
    sum_ = 0
    for i in range(size_arr):
       sum_ += arr[i]
    return float(sum_ / size_arr)

def median_arr(arr, size_arr):
    arr = sorted(arr)
    if size_arr % 2 != 0:
        return float(arr[(size_arr//2)])
    else:
        return float(arr[((size_arr//2) + (size_arr//2) + 1) ] // 2)

arr = [1,4,5,2,5,8,5,2,6,8]
size_arr = len(arr)
print(array_mean(arr, size_arr))
print(median_arr(arr, size_arr))
