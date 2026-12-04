def insertion_sort(arr):
    comps = 0
    shifts = 0
    for j in range(1, len(arr)):
        key = arr[j]
        i = j - 1
        while i >= 0:
            comps += 1
            if arr[i] > key:
                arr[i + 1] = arr[i]
                shifts += 1
                i -= 1
            else:
                break
        arr[i + 1] = key
    return comps, shifts


if __name__ == "__main__":
    tests = [
        ("reverse (worst case)", [4, 3, 2, 1]),
        ("sorted (best case)", [1, 2, 3, 4]),
        ("mixed", [5, 2, 4, 6, 1, 3]),
        ("duplicates", [3, 1, 3, 2, 1]),
        ("single element", [7]),
        ("empty", []),
    ]

    for name, data in tests:
        arr = list(data)
        comps, shifts = insertion_sort(arr)
        assert arr == sorted(data), name
        print(name, data, "->", arr, "comparisons =", comps, "shifts =", shifts)

    print("all tests passed")
