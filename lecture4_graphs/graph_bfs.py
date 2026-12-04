from collections import deque


def build_graph(edges):
    g = {}
    for u, v in edges:
        g.setdefault(u, []).append(v)
        g.setdefault(v, []).append(u)
    for u in g:
        g[u].sort()
    return g


def bfs(g, start):
    dist = {start: 0}
    order = []
    q = deque([start])
    while q:
        u = q.popleft()
        order.append(u)
        for v in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return order, dist


# graph from the slides
g = {1: [2, 3], 2: [1, 4], 3: [1, 4], 4: [2, 3, 5], 5: [4]}

order, dist = bfs(g, 1)
print("bfs order:", order)
print("distances:", dist)
assert order == [1, 2, 3, 4, 5]
assert dist == {1: 0, 2: 1, 3: 1, 4: 2, 5: 3}

g2 = build_graph([(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)])
assert g2 == g

g3 = {1: [2], 2: [1], 3: []}
assert 3 not in bfs(g3, 1)[1]
print("all tests passed")
