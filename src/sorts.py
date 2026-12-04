def selection_sort(arr: list[int]) -> list[int]:
    """Сортировка выбором"""
    if not isinstance(arr, list):
            raise TypeError("Неверный тип для сортировки")
    
    arr = arr.copy()
    for i in range(len(arr) - 1):
        min_index = i

        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

def merge_sort(arr: list[int]) -> list[int]:
    """Сортировка слиянием"""
    if not isinstance(arr, list):
            raise TypeError("Неверный тип для сортировки")
    
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left: list[int], right: list[int]) -> list[int]:
    """Слияние двух частей list"""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result