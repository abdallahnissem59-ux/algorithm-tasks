def max_heapify(arr, i, n, counter):
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        largest = i
        if left < n:
            counter[0] += 1
            if arr[left] > arr[largest]:
                largest = left
        if right < n:
            counter[0] += 1
            if arr[right] > arr[largest]:
                largest = right
        if largest == i:
            return
        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest


def build_max_heap(arr, counter):
    for i in range(len(arr) // 2 - 1, -1, -1):
        max_heapify(arr, i, len(arr), counter)


def heap_sort(arr):
    counter = [0]
    build_max_heap(arr, counter)
    for end in range(len(arr) - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        max_heapify(arr, 0, end, counter)
    return counter[0]


if __name__ == "__main__":
    a = [3, 9, 2, 1, 4, 5]
    build_max_heap(a, [0])
    print("build_max_heap:", a)
    assert a == [9, 4, 5, 1, 3, 2]

    for data in ([16, 4, 10, 14, 7, 9, 3, 2, 8, 1], [1, 2, 3, 4], [4, 3, 2, 1],
                 [3, 1, 3, 2, 1], [7], []):
        arr = list(data)
        comps = heap_sort(arr)
        assert arr == sorted(data), data
        print(data, "->", arr, "comparisons =", comps)

    print("all tests passed")
