import os
import random
import sys
import time

# needs merge_sort and quicksort from lecture 2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "lecture2_divide_and_conquer"))

from heap_sort import heap_sort
from merge_sort import merge_sort
from quicksort import quicksort

sizes = [100, 500, 1000, 2000, 5000]
funcs = {"heap sort": heap_sort, "merge sort": merge_sort, "quicksort": quicksort}
results = {}
for name in funcs:
    results[name] = []

for n in sizes:
    data = random.sample(range(n * 10), n)
    for name, f in funcs.items():
        arr = list(data)
        t = time.perf_counter()
        f(arr)
        results[name].append(time.perf_counter() - t)
    print(n, round(results["heap sort"][-1], 4), round(results["merge sort"][-1], 4), round(results["quicksort"][-1], 4))

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib not installed, no plot")
else:
    for name in funcs:
        plt.plot(sizes, results[name], marker="o", label=name)
    plt.xlabel("n")
    plt.ylabel("time (seconds)")
    plt.title("heap sort vs merge sort vs quicksort")
    plt.legend()
    plt.savefig("heap_benchmark.png")
    print("saved heap_benchmark.png")
