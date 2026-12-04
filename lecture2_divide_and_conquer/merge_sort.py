def merge(left, right):
    res = []
    i = 0
    j = 0
    comps = 0
    while i < len(left) and j < len(right):
        comps += 1
        if left[i] <= right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res += left[i:]
    res += right[j:]
    return res, comps


def merge_sort(arr):
    if len(arr) <= 1:
        return list(arr), 0
    mid = len(arr) // 2
    left, c1 = merge_sort(arr[:mid])
    right, c2 = merge_sort(arr[mid:])
    merged, c3 = merge(left, right)
    return merged, c1 + c2 + c3


if __name__ == "__main__":
    for data in ([9, 4, 7, 1, 6, 3], [1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1],
                 [3, 1, 3, 2, 1], [7], []):
        res, comps = merge_sort(data)
        assert res == sorted(data)
        print(data, "->", res, "comparisons =", comps)

    print("all tests passed")
