def second_largest(arr, arr_size):
    sec_lar = -99999999
    lar = -9999999999
    for i in range(arr_size):
        if arr[i] > lar:
            sec_lar = lar
            lar = arr[i]
        if arr[i] > sec_lar and arr[i] != lar:
            sec_lar = arr[i]
    return sec_lar

arr = [1,4,5,2,5,8,5,2,6,8]
size_arr = len(arr)
print(second_largest(arr, size_arr))
