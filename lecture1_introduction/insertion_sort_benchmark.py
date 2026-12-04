import random
import time

from insertion_sort import insertion_sort

sizes = [100, 500, 1000, 2000, 3000, 4000, 5000]
kinds = ["sorted", "reverse", "random"]

results = {}
for k in kinds:
    results[k] = []

for n in sizes:
    for k in kinds:
        if k == "sorted":
            arr = list(range(n))
        elif k == "reverse":
            arr = list(range(n, 0, -1))
        else:
            arr = random.sample(range(n * 10), n)
        t = time.perf_counter()
        insertion_sort(arr)
        results[k].append(time.perf_counter() - t)
    print(n, round(results["sorted"][-1], 4), round(results["reverse"][-1], 4), round(results["random"][-1], 4))

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib not installed, no plot")
else:
    for k in kinds:
        plt.plot(sizes, results[k], marker="o", label=k)
    plt.xlabel("n")
    plt.ylabel("time (seconds)")
    plt.title("insertion sort running time")
    plt.legend()
    plt.savefig("insertion_sort_benchmark.png")
    print("saved insertion_sort_benchmark.png")
