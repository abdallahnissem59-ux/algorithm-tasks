import random
import time

from graph_bfs import bfs
from graph_dfs import dfs_iterative

sizes = [1000, 2000, 5000, 10000, 20000, 50000, 100000]

results = {"bfs": [], "dfs": []}
xe = []

for v in sizes:
    e = 3 * v
    edges = set()
    while len(edges) < e:
        a = random.randrange(v)
        b = random.randrange(v)
        if a != b:
            edges.add((min(a, b), max(a, b)))
    g = {}
    for a, b in edges:
        g.setdefault(a, []).append(b)
        g.setdefault(b, []).append(a)

    t = time.perf_counter()
    order, dist = bfs(g, 0)
    results["bfs"].append(time.perf_counter() - t)

    # the recursive dfs hits the recursion limit on graphs this big, so use the iterative one
    t = time.perf_counter()
    order2, d, f = dfs_iterative(g, 0)
    results["dfs"].append(time.perf_counter() - t)

    xe.append(v + len(edges))
    print(v, len(edges), round(results["bfs"][-1], 4), round(results["dfs"][-1], 4))

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib not installed, no plot")
else:
    plt.plot(xe, results["bfs"], marker="o", label="bfs")
    plt.plot(xe, results["dfs"], marker="o", label="dfs")
    plt.xlabel("V + E")
    plt.ylabel("time (seconds)")
    plt.title("bfs and dfs running time on random graphs")
    plt.legend()
    plt.savefig("graph_benchmark.png")
    print("saved graph_benchmark.png")
