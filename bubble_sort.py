def bubble_sort(arr):
    for i in range(len(arr) - 1):
        swap = 0
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                aux = arr[j + 1]
                arr[j + 1] = arr[j]
                arr[j] = aux
                swap = 1

        if swap == 0:
            break
    return arr



arr = [10, 9, 8, 99, 7, 6, 5, 4, 3, 2, 1]

bubble_sort(arr)
print(arr)