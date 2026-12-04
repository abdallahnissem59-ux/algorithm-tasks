g = {1: [2, 3], 2: [1, 4], 3: [1, 4], 4: [2, 3, 5], 5: [4]}


def dfs_recursive(g, start):
    d = {}
    f = {}
    order = []
    t = [0]

    def visit(u):
        t[0] += 1
        d[u] = t[0]
        order.append(u)
        for v in g[u]:
            if v not in d:
                visit(v)
        t[0] += 1
        f[u] = t[0]

    visit(start)
    return order, d, f


def dfs_iterative(g, start):
    d = {start: 1}
    f = {}
    order = [start]
    t = 1
    # each item on the stack is a vertex plus which neighbour to try next
    stack = [(start, 0)]
    while stack:
        u, k = stack.pop()
        if k < len(g[u]):
            stack.append((u, k + 1))
            v = g[u][k]
            if v not in d:
                t += 1
                d[v] = t
                order.append(v)
                stack.append((v, 0))
        else:
            t += 1
            f[u] = t
    return order, d, f


order, d, f = dfs_recursive(g, 1)
print("recursive:", order)
for v in sorted(d):
    print("vertex", v, "d =", d[v], "f =", f[v])

order2, d2, f2 = dfs_iterative(g, 1)
print("iterative:", order2)
for v in sorted(d2):
    print("vertex", v, "d =", d2[v], "f =", f2[v])

assert dfs_recursive(g, 1) == dfs_iterative(g, 1)
assert order == [1, 2, 4, 3, 5]
print("both versions agree, all tests passed")
