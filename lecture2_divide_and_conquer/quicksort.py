import random

from merge_sort import merge_sort


def partition(arr, p, r, counter):
    x = arr[r]
    i = p - 1
    for j in range(p, r):
        counter[0] += 1
        if arr[j] <= x:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[r] = arr[r], arr[i + 1]
    return i + 1


def quicksort(arr, p=0, r=None, counter=None):
    if r is None:
        r = len(arr) - 1
    if counter is None:
        counter = [0]
    if p < r:
        q = partition(arr, p, r, counter)
        quicksort(arr, p, q - 1, counter)
        quicksort(arr, q + 1, r, counter)
    return counter[0]


if __name__ == "__main__":
    # the partition example from the sheet
    a = [3, 8, 2, 5, 1, 4, 7, 6]
    q = partition(a, 0, len(a) - 1, [0])
    print("partition:", a, "q =", q + 1)
    assert a == [3, 2, 5, 1, 4, 6, 7, 8] and q == 5

    for data in ([9, 4, 7, 1, 6, 3], [1, 2, 3, 4], [4, 3, 2, 1], [3, 1, 3, 2, 1], [7], []):
        arr = list(data)
        quicksort(arr)
        assert arr == sorted(data)
    print("quicksort tests passed")

    n = 500
    cases = [
        ("random", random.sample(range(n * 10), n)),
        ("sorted", list(range(n))),   # bad case for last-element pivot
        ("reverse", list(range(n, 0, -1))),
    ]
    print("comparisons, quicksort vs merge sort, n =", n)
    for name, data in cases:
        qc = quicksort(list(data))
        _, mc = merge_sort(data)
        print(name, "quicksort =", qc, "merge sort =", mc)
