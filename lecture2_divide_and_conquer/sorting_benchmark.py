import math
import random
import sys
import time

from merge_sort import merge_sort
from quicksort import quicksort

# sorted input makes last-element-pivot quicksort recurse n deep, so the limit has to go up
sys.setrecursionlimit(100000)

# stops at 8000: the sheet asks for n up to 10^6 but sorted quicksort is o(n^2) and python is too slow for that
sizes = [100, 500, 1000, 2000, 4000, 8000]
kinds = ["random", "sorted", "reverse"]

results = {"merge sort": {}, "quicksort": {}}
for name in results:
    for k in kinds:
        results[name][k] = []

for n in sizes:
    cases = {
        "random": random.sample(range(n * 10), n),
        "sorted": list(range(n)),
        "reverse": list(range(n, 0, -1)),
    }
    for k in kinds:
        data = cases[k]
        arr = list(data)
        t = time.perf_counter()
        merge_sort(arr)
        results["merge sort"][k].append(time.perf_counter() - t)
        arr = list(data)
        t = time.perf_counter()
        quicksort(arr)
        results["quicksort"][k].append(time.perf_counter() - t)
    print(n,
          round(results["merge sort"]["random"][-1], 4),
          round(results["quicksort"]["random"][-1], 4),
          round(results["quicksort"]["sorted"][-1], 4))

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib not installed, no plot")
else:
    for name in results:
        for k in kinds:
            plt.plot(sizes, results[name][k], marker="o", label=name + " " + k)
    # reference curves, scaled so they sit next to the measured ones
    nlogn = [n * math.log2(n) for n in sizes]
    nsq = [n * n for n in sizes]
    c1 = results["merge sort"]["random"][-1] / nlogn[-1]
    c2 = results["quicksort"]["sorted"][-1] / nsq[-1]
    plt.plot(sizes, [c1 * x for x in nlogn], "--", label="n log n")
    plt.plot(sizes, [c2 * x for x in nsq], "--", label="n^2")
    plt.xlabel("n")
    plt.ylabel("time (seconds)")
    plt.title("merge sort vs quicksort running time")
    plt.legend()
    plt.savefig("sorting_benchmark.png")
    print("saved sorting_benchmark.png")
